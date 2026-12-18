# Reductions and changes of experiment

1. **Parameter nesting.** Under identical observations, target, loss and
   allowed procedures, $\Theta_-\subseteq\Theta\subseteq\Theta_+$ implies
   $R^*(\Theta_-)\le R^*(\Theta)\le R^*(\Theta_+)$. A small-class upper
   bound or a large-class lower bound alone does not transfer. State the
   embedding and how nuisance parameters are fixed.
2. **Information.** If a parameter-free kernel simulates B from A, applying
   any B procedure to simulated data gives $R_A^*\le R_B^*$ for allowed
   randomized rules (or justify derandomization). A lower bound with
   oracle information can suffice. A known-propensity estimator does not
   give an unknown-propensity upper bound. For approximate simulation,
   bound the risk discrepancy relative to the proposed rate; TV alone
   may not control unbounded loss.
3. **Targets.** In the same experiment and class, write $r(T)$ for
   minimax RMSE. Given an estimate of $S$ with uniform RMSE $e$, adding
   it to an estimate of $T$ gives $r(T+S)\le r(T)+e$ by the triangle
   inequality and taking the infimum. Subtraction gives $r(T)\le r(T+S)+e$.
   Each direction requires a feasible combined rule, possibly after a
   loss-nonincreasing projection. Only subtract finite risks.

   For example, with no data, two states and deterministic outputs in
   $\{0,1,2,4\}$, let $T=(0,2)$ and $S=(2,2)$. Then $e=0$ is possible
   and $r(T)=1$, but $r(T+S)=2$: the midpoint $3$ is forbidden.

   If a hard pair has $T$-gap $\Delta$, its new gap is at
   least $\Delta-|S(\theta_1)-S(\theta_0)|$. Check cancellation before
   reusing it. In [003](../examples/problem_003/solution.md#b-a-fixed-grid-changes-identifiability)
   switching to a grid average leaves the laws identical but erases the
   invisible pair's target gap. The constant path still works. For other
   transformations check the image class and both loss directions; for
   ratios control the denominator.
4. **Design.** Fourier or wavelet diagonalization must preserve the noise
   law, parameter class, target and loss. Do not assume white-noise
   equivalence below a smoothness threshold. Grid aliasing, empirical loss
   and integration against an unknown design distribution can change the
   answer. See [Sobolev design](../knowledge/topics/estimation.md#sobolev-design).
5. **Modifications.** For additive models separate approximation, component
   selection and identifiability. In matrix, network or latent models
   determine whether the estimand is the sampled array, a latent object
   modulo relabeling or a partition. For causal targets derive the
   observed-data identity and specify consistency, exchangeability and
   overlap before reducing to a nuisance product.
