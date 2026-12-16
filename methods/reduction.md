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
3. **Targets.** To transfer between $T$ and $T+S$, exhibit an estimator
   of $S$. The minimax RMSEs differ by at most its uniform RMSE via the
   triangle inequality in both directions. If this is of comparable size
   the lower bound can disappear. Ratios require denominator control.
   For general reparameterization check both directions of loss comparison
   and the image class.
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
