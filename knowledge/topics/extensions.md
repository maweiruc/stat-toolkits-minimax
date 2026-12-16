# Routes beyond the registry

These are starting calculations, **not** verified minimax rates. Use
[reductions](../../methods/reduction.md) and seek a converse before
claiming optimality.

| Structure | Initial calculation | Challenge |
| --- | --- | --- |
| Weak sparsity $\sum \lvert\theta_j\rvert^q\le R_q$, $0\le q\le2$ (count nonzeros at zero) | For $t>0$, $\sum_j\min(\theta_j^2,t^2)\le R_q t^{2-q}$ by splitting at $t$ | Bound false positives and compare dense and tiny-radius classes |
| Sparse additive regression | Compare a support cost $\log {p\choose s}/n$ with $s$ univariate approximation costs | Check centering, correlation and joint identifiability |
| Bandable covariance | Bound truncation bias by the row tail, then control banded noise in operator norm | Compare diagonal and dense submodels, square the correct norm |
| Sparse precision matrix | Control inversion using conditioning, row sparsity and entrywise concentration | Distinguish estimating edges, columns and the whole matrix |
| Inverse estimation | Balance spectral tail with amplified noise | Distinguish polynomial and exponential singular value decay |
| Shape restrictions | Compare monotone or convex approximation by a finite partition | Verify perturbations preserve shape, especially near flat signals |
| Entropy or support size | Check bias from unseen symbols and polynomial approximation of the functional | Perturb rare mass rather than treating the loss as vector estimation |
| Block network | Compare $k^2$ block parameters with $n\log k$ label complexity | Specify which labels are observed, sampling sparsity and permutation invariance |
| Clustering | Compare swapped labels by information distance | Separate weak detection, partial and exact recovery |
| Sequential decisions | Sum gaps times expected pulls, compare alternative environments via conditional KL | Check bounded rewards, action set, comparator and horizon saturation |
| Treatment effects | In a randomized trial use known propensity in each arm; for observational data analyze the product remainder | A conditional curve is not the marginal effect; check confounding and overlap |

For example, in a diagonal inverse sequence with singular values of
order $j^{-a}$, smoothness-$s$ ellipsoid and variance $1/n$, retaining
$m$ coordinates costs $O(m^{2a+1}/n)$ and squared bias $O(m^{-2s})$.
A block of $m$ signs at frequencies $m$ to $2m-1$ with amplitude
$c m^{-s-1/2}$ has bounded Sobolev energy and neighboring KL at most
$C c^2 n m^{-2a-2s-1}$. At $m\asymp n^{1/(2s+2a+1)}$, Assouad
matches the cutoff risk. This calculation assumes independent Gaussian
coordinates, known operator and fixed positive $s$, $a\ge0$; it is
not a transfer theorem to a discretely sampled inverse experiment.
