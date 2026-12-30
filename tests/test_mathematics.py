"""Independent checks of selected records and constructions, not a proof checker."""

from fractions import Fraction as F
from itertools import product
from math import comb, log, log1p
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
        cls.constructions = Path("methods/construction.md").read_text()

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
        point = self.rows["holder_regression_pointwise"]
        self.assertEqual(point["risk_rate"], global_risk["risk_rate"])
        self.assertNotEqual(point["lower"]["method"], global_risk["lower"]["method"])
        self.assertEqual(self.rows["holder_regression_sup_norm"]["risk_rate"],
                         "(log n / n)^{2 beta / (2 beta + d)}")

    def test_regression_claim_matches_balance(self):
        solution = Path("examples/problem_001/solution.md").read_text()
        claim, upper, lower, checks = re.split(
            r"^## (?:Upper bound|Lower bound|Checks and sources)\b", solution, flags=re.M)
        common, comparisons = lower.split("**Assouad.**")
        assouad, fano = comparisons.split("**Fano.**")
        rate = self.rows["holder_regression_global_l2"]["risk_rate"]
        reported = claim.split("$$")[1].split(r"\asymp")[1].strip().rstrip(".")
        self.assertEqual(reported, rate.replace(" ", "").replace("beta", r"\beta"))
        self.assertIn(r"$h\asymp n^{-1/(2\beta+d)}$", upper)
        self.assertIn(r"$C(h^{2\beta}+1/(nh^d))$", upper)
        self.assertIn(r"$Cna^2h^{2\beta+d}H(v,u)$", common)
        self.assertIn(r"$Cna^2h^{2\beta+d}$", assouad)
        self.assertIn(r"$Cna^2h^{2\beta}$", fano)
        self.assertIn(r"$\log M\asymp h^{-d}$", fano)
        self.assertIn(r"$m\delta^2\asymp h^{2\beta}$", checks)
        beta, d = F(2), 2
        t = 1 / (2 * beta + d)  # Keep neighbor KL bounded at h = n^{-t}.
        power = 2 * beta * t
        self.assertEqual(power, 1 - d * t)
        self.assertEqual(power, exponent(rate, beta, d))
        special_case = claim.split(rf"$\beta=d={d}$")[1].split(".")[0]
        self.assertEqual(re.findall(r"\$([^$]+)\$", special_case), [str(power)])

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

    def test_residual_face_and_information_budget(self):
        # Y = 4x + Z, target 3x + y. Center the residual on the translated box.
        box = list(product((1, 3), (2, 4)))
        b = F(3, 4)
        residuals = [(3 - 4*b) * x + y for x, y in box]
        intercept = (min(residuals) + max(residuals)) / 2
        upper = b**2 + max((z - intercept)**2 for z in residuals)
        self.assertGreater(b**2 + max(z**2 for z in residuals), upper)

        # On h_2=1 solve b(1+16u^2)=(3u+1)4u for h_1=u.
        u = b / 4
        self.assertIn(f"$h_1={u}$", self.constructions)
        self.assertIn(f"$V(h)={upper}$", self.constructions)
        t = F(2, 5)
        self.assertIn(f"$t={t}$", self.constructions)
        self.assertEqual(4 * t**2 * (1 + (4*u)**2), 1)
        pair = [(2 + sign*t*u, 3 + sign*t) for sign in (-1, 1)]
        self.assertTrue(all(1 <= x <= 3 and 2 <= y <= 4 for x, y in pair))
        (x0, y0), (x1, y1) = pair
        self.assertEqual((3 * (x1 - x0) + y1 - y0)**2, upper)
        self.assertLessEqual((4 * (x1 - x0))**2 / 2, F(1, 2))
        # The corner has the same residual but cannot be used unscaled.
        self.assertEqual((4 * (3 - 1))**2 / 2, 32)
        corner = F((3 + 1)**2, 1 + 4**2)
        self.assertIn(f"$V(h)={corner}$", self.constructions)
        self.assertLess(corner, upper)

    def test_latent_labels_and_repeated_trials(self):
        # Signed kernel vector (1,-2,1) on p=0,1/2,1.
        left, right = (0, 1), (F(1, 2),)

        def law(prior, trials):
            return tuple(sum(p**s * (1-p)**(trials-s) for p in prior) / F(len(prior))
                         for s in range(trials + 1))  # One specific sequence per count.

        self.assertEqual(law(left, 1), law(right, 1))
        # P(11) separates shared labels, but not independently redrawn labels.
        gap = law(left, 2)[-1] - law(right, 2)[-1]
        self.assertGreater(gap, 0)
        self.assertIn(rf"$\Delta={gap}$", self.constructions)
        self.assertEqual(law(left, 1)[-1]**2, law(right, 1)[-1]**2)

    def test_prior_precedes_random_design(self):
        self.assertIn("$1/d$", Path("methods/lower.md").read_text())
        # Hide uniform index i of +/- e_j. Zero fill costs one iff i=j;
        # on that event the two signs give identical data and midpoint risk one.
        for d in (2, 5, 16):
            costs = [[int(i == j) for i in range(d)] for j in range(d)]
            worst_fixed = max(sum(row) for row in costs) / F(d)
            self.assertEqual(worst_fixed, F(1, d))
            # Under the prior on +/- e_1 the observed vectors coincide only
            # if the missing coordinate is the first one.
            pair = [(sign,) + (0,) * (d - 1) for sign in (-1, 1)]
            ambiguous = sum(len({x[:i] + x[i+1:] for x in pair}) == 1 for i in range(d))
            self.assertEqual(F(ambiguous, d), worst_fixed)
            after_reveal = sum(max(col) for col in zip(*costs)) / F(d)
            self.assertEqual(after_reveal, 1)
            self.assertGreater(after_reveal, worst_fixed)

    def test_axis_checks_miss_interactions(self):
        self.assertIn(r"$E_\theta Y=\theta_1+\theta_2+\theta_1\theta_2$",
                      Path("methods/upper.md").read_text())
        # Fixed rule Y, linear target x+y, nonlinear observation mean.
        for x, y, bias in ((1, 0, 0), (0, 1, 0), (1, 1, 1)):
            mean = x + y + x * y
            self.assertEqual(mean - (x + y), bias)

    def test_overlapping_average_moments(self):
        section = Path("methods/upper.md").read_text().split("**Overlapping averages.**")[1]
        example = section.partition("\n## ")[0]
        wrong, fixed = re.findall(r"\$\((-?\d+/\d+),(-?\d+/\d+)\)\$", example)
        formulas = re.findall(r"\$([^$]+)\$", example)
        for term in (r"(1,0,h^2)", r"(1,0,5h^2/2)", r"h^2/2", "a+b=1", "a+5b/2=0"):
            self.assertIn(term, formulas)
        h = F(1, 3)
        points = (-h, h, -2 * h, 2 * h)
        for pair, residual in ((wrong, h**2 / 2), (fixed, 0)):
            a, b = map(F, pair)
            weights = (a / 2 + b / 4,) * 2 + (b / 4,) * 2
            moments = [sum(w * x**k for w, x in zip(weights, points)) for k in range(3)]
            self.assertEqual(moments, [1, 0, residual])
            if pair == fixed:
                # Independent unit-variance readings, not independent averages.
                variance = sum(w**2 for w in weights)
                self.assertNotEqual(variance, a**2 / 2 + b**2 / 4)
                self.assertIn(f"weight ${weights[0]}$, each outer ${weights[-1]}$",
                              " ".join(example.split()))
                self.assertIn(rf"{variance.numerator}\sigma^2/{variance.denominator}", formulas)

    def test_conditioning_can_restore_cross_terms(self):
        self.assertIn(r"$E[(X+Y)^2\mid XY=1]=4$", Path("methods/upper.md").read_text())
        signs = list(product((-1, 1), repeat=2))
        for pairs, second in ((signs, 2), ([(x, y) for x, y in signs if x*y == 1], 4)):
            self.assertEqual([sum(col) for col in zip(*pairs)], [0, 0])
            self.assertEqual(sum((x+y)**2 for x, y in pairs) / F(len(pairs)), second)

    def test_null_support_in_total_variation(self):
        self.assertIn(r"$P_v\ll P_0$", Path("methods/lower.md").read_text())
        # Moving mass to a null-impossible cell invalidates the density identity.
        p = (F(1, 2), F(1, 2), 0)
        for q in ((1, 0, 0), (F(1, 2), 0, F(1, 2))):
            tv = sum(abs(x-y) for x, y in zip(p, q)) / 2
            restricted = sum(x * abs(y/x - 1) for x, y in zip(p, q) if x) / 2
            self.assertEqual(tv, F(1, 2))
            self.assertEqual(tv - restricted, q[2] / 2)

    def test_joint_shift_and_radius(self):
        self.assertIn(r"$h_j=a_j\sigma_j^2/(2\sqrt v)$", self.constructions)
        for j in (1, 4, 5, 16):
            n = 2**j
            h2 = F(1, 4 * j * n)  # Squared shift in each coordinate.
            self.assertEqual(2 * n * j * h2, F(1, 2))
            self.assertEqual(4 * j**2 * h2, F(j, n))
            self.assertLessEqual(h2, 1)
            self.assertEqual(j**2 * h2 <= F(1, n), j <= 4)
            # One active coordinate fits the smaller ball; copying it across
            # coordinates without rescaling overspends the KL budget.
            single = F(1, 4 * n)
            self.assertEqual(4 * single, F(1, n))
            if j > 1:
                self.assertGreater(2 * n * j * single, F(1, 2))

    def test_singular_support_and_mixing_weights(self):
        # diag(1,0): observing the second coordinate separates the shifts
        # perfectly, contradicting Pinsker with the pseudoinverse alone.
        for m in (1, 4, 32):
            d = (0, F(1, m))
            event_gap = 1 - int(d[1] == 0)
            self.assertGreater(2 * event_gap**2, F(d[0]**2, 2))
            n = m**2
            t = F(1, 8 * m)
            p, q = F(1, 2) + t, F(1, 2) - t
            kl = n * (p * log(p/q) + (1-p) * log((1-p)/(1-q)))
            bound = 8 * n * t**2 / (1 - 2*t)
            self.assertLess(kl, bound)
            self.assertLessEqual(bound, F(1, 6))
            self.assertEqual(n * (p - q)**2, F(1, 16))

            # Hiding labels behind Bernoulli(1/4) and Bernoulli(3/4)
            # components strictly contracts KL; coincident components erase it.
            for contrast in (0, F(1, 2)):
                u, v = F(1, 2) + contrast*t, F(1, 2) - contrast*t
                observed = n * (u * log(u/v) + (1-u) * log((1-u)/(1-v)))
                self.assertLess(observed, kl)
                self.assertEqual(observed == 0, contrast == 0)

    def test_maximum_is_not_spike_location(self):
        lower = Path("methods/lower.md").read_text()
        self.assertIn(r"$\chi^2=(e^{na^2}-1)/M$", lower)
        for m in (2, 5, 16):
            spikes = [tuple(int(i == j) for i in range(m)) for j in range(m)]
            self.assertEqual(len(set(spikes)), m)
            self.assertEqual({max(x) for x in spikes}, {1})  # No scalar packing.
            # Gaussian cross moment = exp(n a^2) raised to the spike overlap.
            base = 1 + F(m, 4)
            second = sum(base**sum(a*b for a, b in zip(x, y))
                         for x, y in product(spikes, repeat=2)) / m**2
            self.assertEqual(second - 1, F(1, 4))
            self.assertGreater(base - 1, second - 1)  # A fixed location costs more.

    def test_target_transfer_requires_feasible_actions(self):
        # No data: deterministic rules are constants. The known shift is +2.
        def rmse(target, actions):
            return min(max(abs(a - t) for t in target) for a in actions)

        allowed = (0, 1, 2, 4)
        self.assertEqual(rmse((2, 2), allowed), 0)
        self.assertEqual(rmse((0, 2), allowed), 1)
        self.assertEqual(rmse((2, 4), allowed), 2)
        self.assertEqual(rmse((2, 4), (*allowed, 3)), 1)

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

    def test_grid_integral_equivalent_rate(self):
        rate = self.rows["quadratic_grid_integral"]["risk_rate"]
        checks = Path("methods/verification.md").read_text()
        self.assertIn(r"$n^{-1}\vee N^{-2\beta}=1/(n\wedge N^{2\beta})$", checks)
        self.assertIn(r"$1+N^{|d-2\beta|}$", checks)
        d = 2
        for twice_beta in (1, 2, 3):
            power = d * exponent(rate, F(twice_beta, 2), d)
            self.assertEqual(power, min(d, twice_beta))
            for N in (2, 16, 256):
                n, smooth = N**d, N**twice_beta
                mse = max(F(1, n), F(1, smooth))
                self.assertEqual(mse, F(1, N**int(power)))
                # A sum in the denominator passes an elbow-only order check.
                wrong = F(1, n + smooth)
                self.assertEqual(mse / wrong, 1 + N**abs(d - twice_beta))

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
        # A list of exponents cannot detect a swap between the two grid targets.
        branches = {
            "A, continuous integral": "regression_uniform_known_variance",
            "B, continuous integral": "grid_integral",
            "B, grid average": "grid_average",
            "C, expectation under the design": "random_unknown_variance",
        }
        for source in (markdown, tex):
            self.assertIn(r"C_\xi\ge3", source)
            self.assertIn(r"C_\xi=1", source)
            self.assertIn(r"n^{-8/9}", source)
            proof, summary = source.split("Checks and limitations")
            # Matching exports can still share an incorrect conclusion.
            _, a, b, c = re.split(r"^(?:## |\\section\*\{)[ABC]\. ", proof, flags=re.M)
            self.assertIn(r"$R_n^*\asymp n^{-1}$", a)
            self.assertIn(r"$R_n^*\asymp n^{-1}\vee n^{-2\beta/d}$", b)
            self.assertIn("$n^{-1}$", b.partition(r"$n^{-1}\sum_i f(x_i)^2$")[2])
            self.assertIn(r"$n^{-1}\vee n^{-8\beta/(4\beta+1)}$", c)
            first, second = " ".join(summary.split()).split(r"$d=5$, $\beta=3/2$")
            self.assertIn(r"$d=1$, $\beta=1/8$, $w=1$", first)
            for label, key in branches.items():
                power = exponent(self.rows["quadratic_" + key]["risk_rate"], F(1, 8), 1)
                self.assertIn(f"{label}: $n^{{-{power}}}$", first)
            power = exponent(self.rows["quadratic_grid_integral"]["risk_rate"], F(3, 2), 5)
            tokens = re.findall(r"\bB\b|\$[^$]+\$|\bintegral\b|\bgrid average\b", second)
            self.assertEqual(tokens[:5], ["B", f"$n^{{-{power}}}$", "integral",
                                          "$n^{-1}$", "grid average"])

    def test_design_and_identifiability(self):
        self.assertEqual(self.rows["sobolev_grid_low_smoothness"]["risk_rate"], "1")
        self.assertIn("2s > d", self.rows["sobolev_regression_fixed_grid_l2"]["regime"])
        for kind in ("parameter_l2", "prediction"):
            row = self.rows["sparse_linear_regression_" + kind]
            self.assertIn("two-sided 2s-sparse", row["regime"])
        # Keep the same sparse contrast; replace orthogonal columns by duplicates.
        for amplitude in (1, 100):
            contrast = (amplitude, -amplitude)
            parameter_gap = sum(x*x for x in contrast)
            for second, expected in (((1, -1), parameter_gap), ((1, 1), 0)):
                fitted = [contrast[0] + x * contrast[1] for x in second]
                self.assertEqual(F(sum(x*x for x in fitted), 2), expected)
            self.assertEqual(F(parameter_gap, 4), F(amplitude**2, 2))
        self.assertEqual(self.rows["epsilon_contaminated_mean"]["status"], "infinite")

    def test_duplicate_columns_need_not_collapse_prediction(self):
        self.assertIn(r"$\sigma^2\operatorname{rank}(X)/n$",
                      Path("examples/problem_002/notes.md").read_text())
        # Columns sqrt(n) e_j, s=n, unit noise. Every fitted mean in the
        # column space is attainable, so projection risk is rank/n.
        for n in (2, 8):
            for axes, risk in (([0] * (n + 1), F(1, n)), ([0, *range(n)], 1)):
                self.assertEqual(axes[0], axes[1])
                self.assertEqual(F(len(set(axes)), n), risk)

    def test_square_design_does_not_fix_sparsity(self):
        # In 002 set p=n, X=sqrt(n) I. Unit noise gives variance 1/n
        # after rescaling. Count supports independently of the rate formula.
        means = self.rows["sparse_normal_means_l2"]["risk_rate"]
        self.assertEqual(means, "sigma^2 s log(ep/s)")
        self.assertIn(r"$\sigma^2 s\log(en/s)/n$", Path("methods/verification.md").read_text())
        for kind in ("parameter_l2", "prediction"):
            row = self.rows["sparse_linear_regression_" + kind]
            self.assertEqual(row["risk_rate"], means + " / n")
        for n in (16, 256, 4096):
            for s in (1, n // 2, n):
                rate = s * (1 + log(n/s)) / n
                cost = (s + log(comb(n, s))) / n
                self.assertLessEqual(rate, cost)
                self.assertLessEqual(cost, 2 * rate)
                if s == 1:
                    self.assertGreater(rate / (s/n), log(n))
                elif s == n:
                    self.assertEqual(rate, 1)

    def test_completion_miss_probability_is_not_uniformly_exponential(self):
        row = self.rows["matrix_completion_frobenius_normalized"]
        self.assertEqual(row["status"], "gap")
        self.assertEqual(row["lower"]["bound"], "B^2 (1-1/D)^m / (4D)")
        self.assertIn(r"$m/(2D^2)\le -m\log(1-1/D)-m/D\le m/D^2$",
                      Path("knowledge/topics/estimation.md").read_text())
        for d in (2, 4, 16, 64):
            # Enumerate the miss event, then compare logs to avoid underflow.
            misses = sum(0 not in draws for draws in product(range(d), repeat=2))
            self.assertEqual(F(misses, d**2), (1 - F(1, d))**2)
            for m in (d**2, d**3):
                excess = -m * log1p(-1/d) - m/d
                self.assertTrue(m/(2*d**2) <= excess <= m/d**2)
                self.assertEqual(excess <= 1, m == d**2)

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
                    # k=n^a: bias imposes a lower limit, variance an upper one.
                    min_rank = mse * d / (2 * smoothness)
                    max_rank = 2 - mse
                    self.assertEqual(min_rank, max_rank)
                    self.assertGreater(min_rank, 1)  # k <= n would block this proof.
                    self.assertLess(mse, 1)  # The first-order term also fits.
                    self.assertEqual(2 - min_rank - 2 * smoothness * min_rank / d, 0)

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
