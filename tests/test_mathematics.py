"""Small independent checks of actual records, not a general formula evaluator."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re
import unittest

from minimax_toolkit.registry_validation import DEFAULT_REGISTRY, load_registry


def exponent(rate, beta, dimension):
    """Positive power of decay for the specific regression formulas under test."""
    if rate == "n^{-1}":
        return F(1)
    grid = re.fullmatch(r"n\^\{-1\} vee n\^\{-(\d+) beta / d\}", rate)
    if grid:
        return min(1, int(grid[1]) * beta / dimension)
    match = re.fullmatch(
        r"(n\^\{-1\} vee )?n\^\{-(\d+) (?P<symbol>beta|s) / "
        r"\((\d+) (?P=symbol) \+ (1|(?:\d+ )?d)\)\}", rate)
    if not match:
        raise ValueError(f"Unrecognized regression formula: {rate}")
    elbow, numerator, _, denominator, term = match.groups()
    offset = 1 if term == "1" else int(term[:-1].strip() or "1") * dimension
    power = int(numerator) * beta / (int(denominator) * beta + offset)
    return min(1, power) if elbow else power


def check_global_balance(record):
    # If h = n^{-t}, loss exponent = 2 beta t.
    for beta, d in ((F(2), 2), (F(1, 3), 4), (F(1), 1)):
        risk = exponent(record["risk_rate"], beta, d)
        t = risk / (2 * beta)
        if not (1 - d * t == risk and 1 - (2 * beta + d) * t == 0
                and 1 - 2 * beta * t == d * t):
            raise AssertionError("variance, neighbor KL or whole-code KL mismatch")


class MathematicalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = load_registry(DEFAULT_REGISTRY)

    def test_holder(self):
        global_risk = self.rows["holder_regression_global_l2"]
        self.assertIn("iid uniform design", global_risk["model"])
        self.assertIn("equally spaced full Cartesian grid", global_risk["model"])
        self.assertIn("n = N^d", global_risk["regime"])
        self.assertEqual(global_risk["target"], "f")
        self.assertEqual(set(global_risk["known"]), {"design", "beta"})
        for row in (global_risk, self.rows["density_estimation_l2"]):
            self.assertEqual(row["status"], "order")
            check_global_balance(row)
        self.assertEqual(exponent(global_risk["risk_rate"], F(2), 2), F(2, 3))
        point = self.rows["holder_regression_pointwise"]
        self.assertEqual(point["risk_rate"], global_risk["risk_rate"])
        self.assertNotEqual(point["lower"]["method"], global_risk["lower"]["method"])
        self.assertEqual(self.rows["holder_regression_sup_norm"]["risk_rate"],
                         "(log n / n)^{2 beta / (2 beta + d)}")

    def test_wrong_denominator_fails_balance(self):
        original = self.rows["holder_regression_global_l2"]
        mutated = dict(original, risk_rate=original["risk_rate"].replace("+ d", "+ 19 d"))
        self.assertNotEqual(mutated, original)
        with self.assertRaisesRegex(AssertionError, "KL mismatch"):
            check_global_balance(mutated)

    def test_gaussian_constants(self):
        for key, risk in (("normal_mean_known_variance", "sigma^2 / n"),
                          ("parametric_d_dimensional_mean", "sigma^2 d / n")):
            row = self.rows[key]
            self.assertEqual((row["status"], row["risk_rate"]), ("exact", risk))

    def test_classification_boundary(self):
        row = self.rows["classification_margin_smoothness"]
        self.assertIn("alpha beta <= d", row["regime"])
        self.assertIn("nondegenerate hypercube", row["regime"])
        self.assertEqual(row["risk_rate"], "n^{-beta (1 + alpha) / (2 beta + d)}")
        # Lipschitz maximizer: radius M/2, half-support and density >= 1/2.
        for gap in (F(1, 2), F(1, 100)):
            ball_mass = 2 * (gap / 2) * F(1, 2) * F(1, 2)
            self.assertGreater(ball_mass, gap / 10)

    def test_quadratic_experiments(self):
        cases = (
            ("regression_uniform_known_variance", "integral w f^2 dx", True, F(1)),
            ("grid_integral", "integral w f^2 dx", True, F(1, 4)),
            ("grid_average", "grid average of f(x_i)^2", True, F(1)),
            ("random_unknown_variance", "integral f^2 dP_X", False, F(2, 3)),
        )
        for name, target, known, expected in cases:
            with self.subTest(name=name):
                record = self.rows["quadratic_" + name]
                self.assertEqual(record["target"], target)
                self.assertEqual("variance" in record["known"], known)
                self.assertEqual(exponent(record["risk_rate"], F(1, 8), 1), expected)
                self.assertEqual(exponent(record["risk_rate"], F(1, 2), 1), 1)
        null = self.rows["quadratic_null_weight"]
        self.assertEqual((null["status"], null["risk_rate"]), ("exact", "0"))
        grid = self.rows["quadratic_grid_integral"]
        self.assertEqual(set(grid["known"]), {"grid", "variance", "weight", "beta"})
        for row in (grid, self.rows["quadratic_regression_uniform_known_variance"]):
            self.assertIn("positive integral", row["regime"])
        self.assertEqual(self.rows["quadratic_grid_average"]["risk_rate"], "n^{-1}")
        for d in (1, 2, 5, 7):
            for beta in (F(1, 8), F(3, 2), F(d, 2), F(d + 1, 2)):
                mse = exponent(grid["risk_rate"], beta, d)
                self.assertEqual(mse, min(1, 2 * beta / d))
        for key in ("quadratic_grid_integral", "quadratic_grid_average"):
            self.assertIn("equally spaced Cartesian grid", self.rows[key]["model"])

    def test_unknown_variance_lower_submodels(self):
        unknown = self.rows["quadratic_random_unknown_variance"]
        self.assertEqual(set(unknown["known"]), {"class_bounds", "beta"})
        self.assertIn("full P_cv", unknown["model"])
        self.assertIn("unknown design and variance", unknown["parameter_class"])
        for condition in ("d=1", "w=1", "fourth moment cap >= 3",
                          "Section 5 lower submodels", "varying designs"):
            self.assertIn(condition, unknown["regime"])
        self.assertIn("(4 beta + 1)", unknown["risk_rate"])

        # At cap one the signs are fair. With within-bin oscillation <= 1,
        # the threshold 2 retains exactly opposite signs for sigma > 3/2.
        for sigma, diff in product((F(8, 5), F(2)), (-1, F(1, 2), 1)):
            gaps = [abs(diff + sigma * (i - j)) for i, j in product((-1, 1), repeat=2)]
            kept = [gap / 2 for gap in gaps if gap > 2]
            self.assertEqual(len(kept), 2)
            self.assertEqual(sum(kept) / 2, sigma)
            self.assertLessEqual(max(abs(g - sigma) for g in kept), F(1, 2))

        # m=n^a bins, M of order n^2/m. Compare fourth power of the
        # oscillation and its square divided by M with the broad-class risk.
        a, beta = F(5, 4), F(1, 5)
        sign_power = min(1, 4 * a * beta, 2 * a * beta + 2 - a)
        self.assertEqual(sign_power, 1)
        self.assertGreater(sign_power, exponent(unknown["risk_rate"], beta, 1))

    def test_export_math_matches_proof(self):
        base = Path("examples/problem_003")
        markdown = (base / "solution.md").read_text()
        tex = (base / "solution.tex").read_text()

        def formulas(source):
            normalized = source.replace(r"\[", "$$").replace(r"\]", "$$")
            return re.findall(r"\$\$(.*?)\$\$|\$([^$]+)\$", normalized, re.S)

        self.assertTrue(formulas(markdown))
        self.assertEqual(formulas(markdown), formulas(tex))
        for source in (markdown, tex):
            self.assertIn(r"C_\xi\ge3", source)
            self.assertIn(r"C_\xi=1", source)
            self.assertIn(r"n^{-8/9}", source)
        for rate in (r"n^{-1}", r"n^{-1/4}", r"n^{-2/3}", r"n^{-3/5}"):
            self.assertIn(rate, markdown.split("## Checks and limitations")[1])

    def test_design_and_identifiability(self):
        self.assertEqual(self.rows["sobolev_grid_low_smoothness"]["risk_rate"], "1")
        self.assertIn("2s > d", self.rows["sobolev_regression_fixed_grid_l2"]["regime"])
        for kind in ("parameter_l2", "prediction"):
            row = self.rows["sparse_linear_regression_" + kind]
            self.assertIn("two-sided 2s-sparse", row["regime"])
            self.assertEqual(row["risk_rate"], "sigma^2 s log(ep/s) / n")
        # Normalized duplicate columns identify only the sum.
        columns = ((1, 1), (1, 1))

        def mean(b):
            return tuple(sum(x * y for x, y in zip(row, b)) for row in columns)

        self.assertEqual(mean((100, 0)), mean((0, 100)))
        self.assertEqual(self.rows["epsilon_contaminated_mean"]["status"], "infinite")

    def test_low_rank_subspace(self):
        row = self.rows["low_rank_matrix_denoising_frobenius"]
        self.assertIn("iid centered Gaussian", row["model"])
        self.assertIn("without normalization", row["loss"])
        self.assertEqual(row["risk_rate"], "sigma^2 r (d1 + d2)")
        # Restricting to r full rows or columns recovers at least half the scale.
        for d1, d2, r in ((2, 17, 1), (13, 3, 2), (4, 4, 4)):
            self.assertGreaterEqual(2 * r * max(d1, d2), r * (d1 + d2))

    def test_paired_nuisance_targets(self):
        for key in ("mar_known_propensity", "mar_fixed_density_factor",
                    "missing_at_random_mean_response_holder_nuisance"):
            row = self.rows[key]
            self.assertIn("(Z,A,AY)", row["model"])
            self.assertRegex(row["model"], r"independent (?:of Y )?given Z")
            self.assertEqual(row["target"], "E Y")
            self.assertEqual(row["loss"], "squared error")
        mar = self.rows["missing_at_random_mean_response_holder_nuisance"]
        self.assertIn("g=f_Z/a", mar["parameter_class"])
        self.assertIn("g bounded away from zero", mar["parameter_class"])

        # Independence would force the covariance to vanish; E(AY) alone
        # would be estimable by a sample mean regardless of smoothness.
        for key in ("conditional_covariance_uniform_design",
                    "expected_conditional_covariance_holder_nuisance"):
            row = self.rows[key]
            self.assertIn("(Z,A,Y)", row["model"])
            self.assertRegex(row["model"], r"(arbitrary|unrestricted) conditional association")
            self.assertEqual(row["target"], "E cov(Y,A given Z)")
            self.assertEqual(row["loss"], "squared error")
            self.assertIn("empirical AY minus", row["upper"]["method"])

    def test_paired_nuisance_experiments(self):
        known = self.rows["mar_known_propensity"]
        self.assertIn("propensity", known["known"])
        self.assertEqual(known["risk_rate"], "n^{-1}")
        experiments = (
            ("mar_fixed_density_factor", "g=f_Z/a=1/2", "g"),
            ("conditional_covariance_uniform_design", "uniform Z", "uniform_design"),
            ("missing_at_random_mean_response_holder_nuisance", "unknown propensity", None),
            ("expected_conditional_covariance_holder_nuisance", "unrestricted conditional association", None),
        )
        for key, model, info in experiments:
            with self.subTest(key=key):
                row = self.rows[key]
                self.assertIn(model, row["model"])
                self.assertIn("alpha + beta < d/2", row["regime"])
                self.assertEqual(row["status"], "order")
                self.assertNotIn("propensity", row["known"])
                if info:
                    self.assertEqual(set(row["known"]), {info, "alpha", "beta"})
                else:
                    self.assertEqual(set(row["known"]), {"smoothness", "class_bounds"})
                    self.assertIn("strict (3.1) gamma/(2 gamma + d) > max(alpha,beta)/d", row["regime"])
                    self.assertIn("(d - 2 alpha - 2 beta)/(d + 2 alpha + 2 beta)", row["regime"])
                    self.assertTrue(row["upper"]["proof"].endswith("#upper-conditions"))
                # k^{-2S/d} = k/n^2 for MSE; neighbor mixture term n^2 k^{-1-2S/d}.
                for d, smoothness in ((1, F(1, 4)), (3, F(5, 4))):
                    power = row["risk_rate"].replace("(alpha + beta)", "beta").replace(
                        "2 alpha + 2 beta", "2 beta")
                    mse = exponent(power, smoothness, d)
                    rank = 2 - mse
                    self.assertGreater(rank, 1)
                    self.assertEqual(2 * smoothness * rank / d, mse)
                    self.assertEqual(2 - rank - 2 * smoothness * rank / d, 0)

    def test_density_smoothness_slack(self):
        for a, b, d in ((F(1, 8), F(1, 8), 1), (F(1, 2), F(3, 4), 3),
                        (F(2), F(1, 4), 5)):
            s = a + b
            rho = 2 * s / (2 * s + d)
            lam = 1 - 2 * rho
            threshold = lam * max(a, b) / d
            for eta in (threshold, threshold + F(1, 100)):
                # Slack for a discarded pair and the quadratic inverse remainder.
                slack = s / d + eta + lam * min(a, b) / d - rho
                if eta == threshold:
                    self.assertEqual(slack, 0)
                    continue
                tau = min(lam, slack * d / min(a, b)) / 2
                self.assertGreater(tau, 0)
                self.assertGreater(slack - tau * min(a, b) / d, 0)
                self.assertGreater(s / d + 2 * eta, rho)

    def test_block_inverse_correction(self):
        # Two-dimensional weighted Gram with one low and one high coordinate.
        x, y = (F(1), F(2, 3)), (F(1, 3), F(-1, 4))
        for delta in (F(1, 8), F(1, 16), F(1, 32)):
            low, cross, high = 1 + delta / 2, delta / 3, 1 - delta / 4
            det = low * high - cross**2
            direct = (x[0] * (high * y[0] - cross * y[1]) +
                      x[1] * (low * y[1] - cross * y[0])) / det
            base = x[0] * y[0] / low
            uv = (x[1] - cross * x[0] / low) * (y[1] - cross * y[0] / low)
            self.assertEqual(direct, base + uv / (high - cross**2 / low))
            corrected = base + uv * (1 - (high - 1))
            self.assertLess(abs(direct - corrected), abs(uv) * delta**2)
            self.assertGreater(abs(direct - (base + uv)), abs(uv) * delta**2)

    def test_projection_chain_centering(self):
        # Uniform four-point design. K projects onto the two within-bin
        # contrasts; its diagonal equals its rank r=2. The identity block
        # in the middle subtracts the composition K*K = K.
        cells = range(4)

        def kernel(i, j):
            return 4 * (i == j) - 2 * (i // 2 == j // 2)

        def centered(x, y, z):
            return kernel(x, y) * kernel(y, z) - kernel(x, z)

        for i, j in product(cells, repeat=2):
            self.assertEqual(sum(centered(i, y, j) for y in cells), 0)
            self.assertEqual(sum(centered(x, i, j) for x in cells), 0)
            self.assertEqual(sum(centered(i, j, z) for z in cells), 0)
        second = F(sum(centered(*t)**2 for t in product(cells, repeat=3)), 4**3)
        self.assertEqual(second, 2**2 - 2)
        # Enumerate independent folds of size two; only identical tuples survive.
        sums = (sum(centered(x, y, z) for x in t[:2] for y in t[2:4] for z in t[4:])
                for t in product(cells, repeat=6))
        self.assertEqual(F(sum(s**2 for s in sums), 4**6 * 8**2), second / 2**3)

    def test_rare_outliers_and_squared_risk(self):
        # Z_n=n with probability 1/n, else zero. Even n Z_n -> 0 in probability.
        for n in (10, 100, 1000):
            probability = F(1, n)
            self.assertLess(probability, F(1, 3))
            self.assertEqual(probability * n**2, n)
        self.assertEqual(self.rows["multinomial_estimation_l2"]["risk_rate"], "n^{-1}")

    def test_testing_energy(self):
        for key, symbol in (("nonparametric_testing_sobolev_l2", "beta"),
                            ("holder_density_uniformity_testing_l1", "s")):
            row = self.rows[key]
            self.assertEqual(row["kind"], "testing")
            self.assertIn(f" {symbol} / ", row["separation_rate"])
            for beta, d in ((F(1), 2), (F(2), 1), (F(1, 2), 3)):
                radius = exponent(row["separation_rate"], beta, d)
                cutoff = radius / beta
                # Energy versus null SD, then the mixture second moment.
                self.assertEqual(2 * radius, 1 - d * cutoff / 2)
                self.assertEqual(2 - 4 * radius - d * cutoff, 0)

    def test_multinomial_collision_scale(self):
        row = self.rows["multinomial_uniformity_testing_l1"]
        power = re.fullmatch(r"d\^\{(\d+/\d+)\} / sqrt\(n\)", row["separation_rate"])
        self.assertIsNotNone(power)
        # At the threshold n^2 radius^4 / d must stay constant as d grows.
        self.assertEqual(4 * F(power[1]) - 1, 0)
