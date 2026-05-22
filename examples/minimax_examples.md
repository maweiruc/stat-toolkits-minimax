# Minimax rate examples

这份文档整理常见统计问题中的 minimax rates。为避免混淆，默认约定如下：

- \(n\)：样本量；
- \(p,d\)：维度；
- \(s\)：稀疏度；
- \(\alpha\)：光滑度；
- \(r\)：矩阵秩或子空间维度；
- \(K\)：类别数或离散 alphabet size；
- \(\sigma^2\)：噪声方差；
- 表格中的 rate 一般指 **risk rate**；
- 如果损失是平方损失，则 risk rate 是 estimator error rate 的平方；
- 对于 covariance、matrix、classification、testing、bandit 等问题，rate 强烈依赖具体 loss，因此表格里会尽量写清楚 loss。

需要注意：下面很多 rate 是 “canonical rate”，即在标准正则条件、适当归一化和常见损失下成立。具体论文中的常数、log factor、稀疏区间、设计矩阵条件和边界情形可能不同。

---

## 1. 总体模板

Minimax risk 通常写作

\[
R_n^*(\Theta,L)
=
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta).
\]

如果

\[
R_n^*(\Theta,L)\asymp r_n,
\]

则称 \(r_n\) 是该问题的 minimax rate。

常见基本形状：

\[
\text{parametric:}\qquad \frac{\text{effective dimension}}{n},
\]

\[
\text{nonparametric:}\qquad n^{-2\alpha/(2\alpha+d)},
\]

\[
\text{sparse high-dimensional:}\qquad \frac{s\log(p/s)}{n},
\]

\[
\text{low-rank matrix:}\qquad \frac{r(m_1+m_2)}{n},
\]

\[
\text{mildly ill-posed inverse problem:}\qquad n^{-2\alpha/(2\alpha+2\beta+d)},
\]

\[
\text{nonparametric testing separation:}\qquad n^{-2\alpha/(4\alpha+d)}.
\]

---

## 2. Parametric estimation

参数模型的典型规律是：

\[
\text{risk}
\asymp
\frac{\text{dimension}}{n}.
\]

| 问题 | 参数空间 / 模型 | 损失 | minimax rate |
|---|---|---|---|
| 一维正态均值 | \(X_i\sim N(\theta,\sigma^2)\) | \((\hat\theta-\theta)^2\) | \(\sigma^2/n\) |
| \(p\)-维正态均值 | \(X_i\sim N(\theta,\sigma^2 I_p)\) | \(\lVert\hat\theta-\theta\rVert_2^2\) | \(\sigma^2 p/n\) |
| Bernoulli 参数 | \(X_i\sim \mathrm{Bernoulli}(p)\) | \((\hat p-p)^2\) | \(1/n\) |
| \(K\)-类别 multinomial | \(p\in\Delta^{K-1}\) | \(\lVert\hat p-p\rVert_2^2\) | \(K/n\) |
| \(K\)-类别 multinomial | \(p\in\Delta^{K-1}\) | \(\lVert\hat p-p\rVert_1\) | \(\sqrt{K/n}\) |
| 固定维线性回归 | \(Y=X\beta+\varepsilon\), \(\beta\in\mathbb R^p\), \(p\) fixed | \(\lVert\hat\beta-\beta\rVert_2^2\) | \(p/n\) |
| 固定维 GLM | \(p\) fixed, regular GLM | squared parameter error | \(p/n\) |
| regular \(k\)-dimensional parametric family | LAN / regular model | squared parameter error | \(k/n\) |
| regular scalar functional | pathwise differentiable \(T(P)\) | \((\hat T-T)^2\) | \(1/n\) |
| quantile estimation | density positive at quantile | squared error | \(1/n\) |
| empirical CDF | distribution-free | \(\mathbb E\lVert\hat F-F\rVert_\infty\) | \(n^{-1/2}\) |

备注：

- 一维均值估计的 estimator error 是 \(n^{-1/2}\)，平方风险是 \(n^{-1}\)。
- 多维 parametric estimation 的平方风险一般是 \(p/n\)，前提是 \(p\) 不随 \(n\) 过快增长，或者模型仍处在 regular regime。

---

## 3. Nonparametric regression and density estimation

经典规律：

\[
\text{MSE / integrated squared risk}
\asymp
n^{-2\alpha/(2\alpha+d)}.
\]

这里 \(\alpha\) 是 smoothness，\(d\) 是 covariate dimension。

| 问题 | 函数类 / 模型 | 损失 | minimax rate |
|---|---|---|---|
| 非参数回归 | \(f\in\mathcal H^\alpha([0,1]^d)\) | \(\mathbb E\lVert\hat f-f\rVert_2^2\) | \(n^{-2\alpha/(2\alpha+d)}\) |
| Gaussian white noise model | \(dY=f\,dt+n^{-1/2}dW\), \(f\in\mathcal H^\alpha\) | \(L_2^2\) | \(n^{-2\alpha/(2\alpha+d)}\) |
| 密度估计 | \(p\in\mathcal H^\alpha([0,1]^d)\) | \(\mathbb E\lVert\hat p-p\rVert_2^2\) | \(n^{-2\alpha/(2\alpha+d)}\) |
| 密度估计 | smooth density | squared Hellinger loss | \(n^{-2\alpha/(2\alpha+d)}\) |
| \(L_2\) error 本身 | \(f\in\mathcal H^\alpha\) | \(\mathbb E\lVert\hat f-f\rVert_2\) | \(n^{-\alpha/(2\alpha+d)}\) |
| pointwise estimation | estimate \(f(x_0)\) | MSE | \(n^{-2\alpha/(2\alpha+d)}\) |
| sup-norm estimation | \(f\in\mathcal H^\alpha\) | \(\mathbb E\lVert\hat f-f\rVert_\infty\) | \((n/\log n)^{-\alpha/(2\alpha+d)}\) |
| derivative estimation | estimate \(D^m f\), \(m<\alpha\) | \(L_2^2\) | \(n^{-2(\alpha-m)/(2\alpha+d)}\) |
| one-dimensional Sobolev regression | \(f\in W^\alpha_2([0,1])\) | \(L_2^2\) | \(n^{-2\alpha/(2\alpha+1)}\) |
| Lipschitz regression | \(\alpha=1,d=1\) | \(L_2^2\) | \(n^{-2/3}\) |
| twice differentiable regression | \(\alpha=2,d=1\) | \(L_2^2\) | \(n^{-4/5}\) |
| \(d\)-dim twice differentiable regression | \(\alpha=2\) | \(L_2^2\) | \(n^{-4/(4+d)}\) |
| anisotropic smoothness | smoothness \(\alpha_1,\dots,\alpha_d\) | \(L_2^2\) | \(n^{-2\bar\alpha/(2\bar\alpha+d)}\), where \(\bar\alpha^{-1}=d^{-1}\sum_j\alpha_j^{-1}\) |
| CDF estimation | no smoothness required | \(\mathbb E\lVert\hat F-F\rVert_\infty\) | \(n^{-1/2}\) |

经典 bias-variance tradeoff：

\[
\text{bias}^2\asymp h^{2\alpha},
\qquad
\text{variance}\asymp \frac{1}{nh^d}.
\]

平衡得到：

\[
h\asymp n^{-1/(2\alpha+d)},
\qquad
r_n\asymp n^{-2\alpha/(2\alpha+d)}.
\]

---

## 4. Additive and sparse additive models

Additive models 可以避免完整 \(d\)-维非参数估计的 curse of dimensionality。Sparse additive models 的 rate 通常由两部分组成：

1. 找出 active components 的 subset selection cost；
2. 对每个 active component 做一维非参数估计的 cost。

| 问题 | 模型 | 损失 | canonical minimax rate |
|---|---|---|---|
| additive regression, \(d\) fixed | \(f(x)=\sum_{j=1}^d f_j(x_j)\) | \(L_2^2\) | \(d\,n^{-2\alpha/(2\alpha+1)}\) |
| sparse additive regression | only \(s\) active components | \(L_2^2\) | \(\frac{s\log(d/s)}{n}+s n^{-2\alpha/(2\alpha+1)}\) |
| sparse additive RKHS | \(f_j\in\mathcal H\) | \(L_2^2\) | \(\frac{s\log d}{n}+s\nu_n^2\) |
| finite-rank RKHS additive model | rank \(M\) univariate RKHS | \(L_2^2\) | \(\frac{s\log d}{n}+\frac{sM}{n}\) |
| polynomial additive model | \(K\)-dimensional component basis | \(L_2^2\) | \(\frac{s\log d}{n}+\frac{sK}{n}\) |
| Sobolev sparse additive model | univariate smoothness \(\alpha\) | \(L_2^2\) | \(\frac{s\log d}{n}+s n^{-2\alpha/(2\alpha+1)}\) |

这里 \(\nu_n^2\) 表示单变量 RKHS 函数估计的 minimax risk。

---

## 5. Sparse high-dimensional estimation

高维稀疏问题的核心规律：

\[
\text{risk}
\asymp
\frac{\text{sparsity}\times\text{model-selection complexity}}{n}.
\]

最经典形式：

\[
\frac{s\log(p/s)}{n}.
\]

| 问题 | 参数空间 / 模型 | 损失 | minimax rate |
|---|---|---|---|
| sparse normal means | \(\lVert\theta\rVert_0\le s\), noise variance \(\sigma^2\) | \(\lVert\hat\theta-\theta\rVert_2^2\) | \(\sigma^2 s\log(ep/s)\), sparse regime |
| sparse normal means, noise \(1/n\) | \(\lVert\theta\rVert_0\le s\) | \(\ell_2^2\) | \(\frac{s\log(ep/s)}{n}\) |
| dense normal means | no sparsity, \(\theta\in\mathbb R^p\) | \(\ell_2^2\) | \(\sigma^2 p\) for one observation; \(\sigma^2 p/n\) for \(n\) iid observations |
| sparse linear regression | \(\lVert\beta\rVert_0\le s\), Gaussian noise | \(\ell_2^2\) | \(\frac{\sigma^2 s\log(ep/s)}{n}\) |
| sparse linear prediction | same | \(n^{-1}\lVert X(\hat\beta-\beta)\rVert_2^2\) | \(\frac{\sigma^2 s\log(ep/s)}{n}\) |
| support known linear regression | support \(S\) known, \(|S|=s\) | \(\ell_2^2\) | \(\frac{\sigma^2 s}{n}\) |
| support unknown linear regression | support unknown, \(|S|=s\) | \(\ell_2^2\) | \(\frac{\sigma^2 s\log(ep/s)}{n}\) |
| Lasso parameter error | \(\lVert\beta\rVert_0\le s\) | \(\ell_2\) error | \(\sqrt{\frac{s\log p}{n}}\) |
| Lasso squared parameter risk | \(\lVert\beta\rVert_0\le s\) | \(\ell_2^2\) | \(\frac{s\log p}{n}\) |
| Lasso \(\ell_1\) error | \(\lVert\beta\rVert_0\le s\) | \(\ell_1\) error | \(s\sqrt{\frac{\log p}{n}}\) |
| sparse logistic regression | \(\lVert\beta\rVert_0\le s\) | \(\ell_2^2\) | \(\frac{s\log p}{n}\) |
| sparse GLM | \(\lVert\beta\rVert_0\le s\) | squared parameter error | \(\frac{s\log p}{n}\) |
| group sparse regression | \(s_g\) active groups among \(G\) groups; total active dimension \(s\) | squared error | \(\frac{s_g\log(G/s_g)+s}{n}\) |
| sparse precision-vector estimation | sparse column or row | \(\ell_2^2\) | \(\frac{s\log p}{n}\) |

重要区别：

\[
\text{support known: } \frac{s}{n},
\qquad
\text{support unknown: } \frac{s\log(p/s)}{n}.
\]

多出来的 \(\log(p/s)\) 是 model selection complexity。

---

## 6. Weak sparsity and \(\ell_q\)-balls

弱稀疏性通常写作：

\[
\beta\in B_q(R_q),\qquad 0<q\le 1.
\]

典型结果：

| 问题 | 参数空间 | 损失 | canonical minimax rate |
|---|---|---|---|
| high-dimensional linear regression | \(\beta\in B_q(R_q)\), \(0\le q\le 1\) | \(\ell_2^2\) | \(R_q\left(\frac{\log p}{n}\right)^{1-q/2}\) |
| high-dimensional prediction | \(\beta\in B_q(R_q)\) | prediction error | \(R_q\left(\frac{\log p}{n}\right)^{1-q/2}\) |
| sparse case as \(q=0\) | \(\lVert\beta\rVert_0\le s\) | \(\ell_2^2\) | roughly \(\frac{s\log p}{n}\), refined as \(\frac{s\log(p/s)}{n}\) |
| weak sparse normal means | \(\theta\in B_q(R_q)\) | \(\ell_2^2\) | \(R_q(\sigma^2\log p)^{1-q/2}\), with regime-dependent caps |
| weak sparse covariance row | row-wise \(\ell_q\) sparsity | operator norm error | \(s_0(p)\left(\frac{\log p}{n}\right)^{(1-q)/2}\) |

---

## 7. Covariance and precision matrix estimation

这里必须明确 norm。不同 norm 下的 minimax rate 和 optimal estimator 可以不同。

| 问题 | 参数空间 | 损失 / error metric | canonical rate |
|---|---|---|---|
| dense covariance | bounded eigenvalues | operator norm error | \(\sqrt{p/n}+p/n\) |
| dense covariance | bounded eigenvalues | squared Frobenius risk | \(p^2/n\) |
| dense covariance | bounded eigenvalues | normalized Frobenius risk \(p^{-1}\lVert\hat\Sigma-\Sigma\rVert_F^2\) | \(p/n\) |
| bandable covariance | polynomial off-diagonal decay | operator norm error | \(n^{-\alpha/(2\alpha+1)}+\sqrt{\log p/n}\), typical form |
| bandable covariance | same | Frobenius-type loss | different from operator-norm rate |
| sparse covariance | row-wise \(\ell_q\) sparsity | operator norm error | \(s_0(p)\left(\frac{\log p}{n}\right)^{(1-q)/2}\), plus possible diagonal/log terms |
| sparse covariance, exact sparsity | at most \(s_0\) large entries per row | operator norm error | \(s_0\sqrt{\frac{\log p}{n}}\) |
| sparse precision matrix | row-wise \(\ell_q\) sparsity | matrix operator norm error | \(s_0(p)\left(\frac{\log p}{n}\right)^{(1-q)/2}\) |
| sparse precision matrix, exact sparsity | row sparsity \(s_0\) | operator norm error | \(s_0\sqrt{\frac{\log p}{n}}\) |
| Gaussian graphical model | sparse precision support | edge selection | threshold scale \(\sqrt{\log p/n}\) |
| principal subspace estimation | rank \(r\), eigengap \(\Delta\) | squared subspace loss | \(\frac{r(p-r)}{n\Delta^2}\), standard PCA regime |
| sparse PCA | sparse leading eigenvector | subspace loss | roughly \(\frac{s\log(p/s)}{n\lambda^2}\), regime dependent |

备注：

- 如果表中写的是 “operator norm error”，不是 squared operator norm risk。
- 如果需要 squared operator risk，要对 error rate 再平方。
- Sparse covariance 的精确表达依赖是否包含 diagonal estimation term、eigenvalue boundedness、sub-Gaussian assumptions、以及 \(s_0(p)\) 的定义。

---

## 8. Low-rank matrix estimation and matrix completion

核心规律：

\[
\text{degrees of freedom}
\asymp
r(m_1+m_2-r)
\approx
r(m_1+m_2).
\]

| 问题 | 参数空间 / 模型 | 损失 | canonical minimax rate |
|---|---|---|---|
| low-rank trace regression | \(A\in\mathbb R^{m_1\times m_2}\), \(\mathrm{rank}(A)\le r\) | normalized Frobenius risk | \(\frac{\sigma^2 r(m_1+m_2)}{n}\) |
| full matrix denoising | observe all entries with noise | Frobenius squared risk | \(\sigma^2 r(m_1+m_2)\) |
| matrix completion | observe \(n\) noisy entries | normalized Frobenius risk | \(\frac{r(m_1+m_2)\log m}{n}\), often up to logs |
| one-bit matrix completion | low-rank latent matrix + binary observations | prediction / Frobenius-type risk | low-rank complexity over \(n\), link-dependent |
| robust matrix completion | low-rank + sparse corruption | Frobenius-type risk | low-rank term + sparse-corruption term, often up to logs |
| reduced-rank regression | coefficient matrix rank \(r\) | prediction / Frobenius risk | \(\frac{r(p+q)}{n}\) |
| low-rank covariance / spiked covariance | rank \(r\) spike | spectral / subspace loss | depends on eigengap and sparsity; see PCA row |

这里 \(m=\max(m_1,m_2)\)。Matrix completion 的 log factor 很常见，是否可去除取决于 sampling model、incoherence 和 estimator。

---

## 9. Inverse problems and deconvolution

Inverse problem 会因为 operator smoothing 而变慢。设 ill-posedness index 为 \(\beta\)。

| 问题 | 条件 | 损失 | minimax rate |
|---|---|---|---|
| mildly ill-posed inverse problem | smoothness \(\alpha\), ill-posedness \(\beta\) | \(L_2^2\) | \(n^{-2\alpha/(2\alpha+2\beta+d)}\) |
| ordinary smooth deconvolution | error characteristic function decays as \(|t|^{-\beta}\) | \(L_2^2\) | \(n^{-2\alpha/(2\alpha+2\beta+d)}\) |
| severely ill-posed inverse problem | singular values decay exponentially | \(L_2^2\) | logarithmic rate, e.g. \((\log n)^{-c}\) |
| super-smooth deconvolution | Gaussian-like error distribution | \(L_2^2\) | logarithmic rate |
| nonparametric IV | compact conditional expectation operator | \(L_2^2\) | inverse-problem rate depending on source condition and singular values |
| tomography / Radon transform | inverse Radon operator | \(L_2^2\) | nonparametric rate slowed by ill-posedness |

---

## 10. Shape-constrained estimation

Shape constraints produce nonstandard rates, often involving cube-root asymptotics.

| 问题 | 约束 | 损失 | typical minimax rate |
|---|---|---|---|
| isotonic regression, 1D | monotone sequence/function | global normalized squared risk | \(n^{-2/3}\), in bounded-variation regimes |
| isotonic pointwise estimation | monotone with positive slope near point | pointwise squared error | \(n^{-2/3}\) |
| monotone density estimation | decreasing density | pointwise squared error | \(n^{-2/3}\) |
| Lipschitz regression, 1D | \(\alpha=1\) Hölder | \(L_2^2\) | \(n^{-2/3}\) |
| convex regression, 1D smooth case | convex + smooth | integrated squared risk | often \(n^{-4/5}\)-type under twice-smooth regimes |
| log-concave density | log-concavity | Hellinger / KL-type risk | dimension-dependent, nonstandard |

备注：

- 对 shape-constrained problems，具体 rate 对局部曲率、是否有 Lipschitz/variation bound、global vs pointwise loss 非常敏感。
- 表格中保留最常见的 canonical forms。

---

## 11. Classification and statistical learning

分类问题常看 excess risk：

\[
\mathcal E(\hat g)
=
R(\hat g)-R(g^*).
\]

| 问题 | 条件 | 损失 | minimax rate |
|---|---|---|---|
| VC classification | VC dimension \(V\), no margin | excess risk | \(\sqrt{V/n}\) |
| VC classification with Massart noise | noise bounded away from \(1/2\) | excess risk | \(V/n\), up to constants/logs |
| plug-in classifier | \(\eta(x)=P(Y=1\mid X=x)\in\mathcal H^\beta\), margin exponent \(\gamma\) | excess risk | \(n^{-\beta(1+\gamma)/(2\beta+d)}\) |
| no margin plug-in | \(\gamma=0\) | excess risk | \(n^{-\beta/(2\beta+d)}\) |
| strong margin plug-in | large \(\gamma\) | excess risk | can be faster than \(n^{-1}\) in some regimes |
| \(k\)-NN classification | smooth \(\eta\), margin condition | excess risk | same plug-in rate order |
| manifold classification | intrinsic dimension \(m\) | excess risk | replace \(d\) by \(m\) |
| finite policy classification | finite class \(\Pi\) | excess risk | \(\sqrt{\log|\Pi|/n}\) |

备注：

- 分类 rate 通常不是 parameter estimation rate，而是 excess risk rate。
- Margin condition 越强，classification 越容易。

---

## 12. Testing and detection

Testing 的 minimax rate 通常是 **separation radius**，不是 estimation risk。要区分：

- \(\rho_n\)：alternative 在某个 norm 下需要离 null 多远；
- \(\rho_n^2\)：separation radius 的平方。

| 问题 | Null vs alternative | separation radius |
|---|---|---|
| normal mean testing, dense alternative | \(H_0:\theta=0\), \(\theta\in\mathbb R^p\) | \(\lVert\theta\rVert_2^2\asymp \sigma^2\sqrt{p}\), one observation; with \(n\) iid, divide by \(n\) |
| nonparametric signal detection | \(f\in W^\alpha_2([0,1]^d)\) | \(\rho_n\asymp n^{-2\alpha/(4\alpha+d)}\) |
| density goodness-of-fit | smooth alternatives | \(\rho_n\asymp n^{-2\alpha/(4\alpha+d)}\) |
| two-sample smooth testing | smooth density difference | similar \(n^{-2\alpha/(4\alpha+d)}\) |
| sparse linear regression testing | \(H_0:\beta=0\), \(s\)-sparse alternative | \(\rho_n\asymp \sqrt{\frac{s}{n}\log(1+\sqrt p/s)}\) in one common \(p<n\) Gaussian-design regime |
| sparse linear regression testing, squared radius | same | \(\rho_n^2\asymp \frac{s}{n}\log(1+\sqrt p/s)\) |

备注：

- Testing rate 往往比 estimation rate 快。
- 非参数 estimation 的 exponent 是 \(2\alpha/(2\alpha+d)\)，testing separation 的 exponent 是 \(2\alpha/(4\alpha+d)\)。

---

## 13. Network models

Network problems 的 minimax rates 与 classical iid nonparametrics 不同，因为 node labels / latent order 通常不可识别。

| 问题 | 模型 | 损失 | minimax rate / threshold |
|---|---|---|---|
| graphon estimation, SBM | \(k\)-block graphon | MSE | \(\frac{\log k}{n}+\frac{k^2}{n^2}\) |
| Hölder graphon | smoothness \(0<\alpha<1\) | MSE | \(n^{-2\alpha/(\alpha+1)}\) |
| Hölder graphon | \(\alpha\ge 1\) | MSE | \(\frac{\log n}{n}\) |
| sparse graphon | sparsity factor \(\rho\) | MSE / \(\delta_2\)-type | dense rate modified by \(\rho\), regime dependent |
| SBM community detection | \(k\) communities | mismatch ratio | exponential-type rates in signal-to-noise ratio |
| two-block SBM exact recovery | \(p=a\log n/n,\ q=b\log n/n\) | exact recovery threshold | \((\sqrt a-\sqrt b)^2>2\) |

备注：

- Graphon estimation rate 中 \(n\) 是 node number，不是 edge sample size。
- Exact recovery threshold 不是 minimax risk rate，但常作为 network inference 的 fundamental limit。

---

## 14. Functional estimation

估计 functional 可能比估计整个函数容易。常见现象是 **elbow phenomenon**：当 smoothness 足够高时可以达到 parametric rate，否则 slower。

| 问题 | Functional | 函数类 | minimax MSE rate |
|---|---|---|---|
| regular linear functional | \(T(f)=\int f(x)w(x)\,dx\) | smooth \(f\) | often \(n^{-1}\) |
| point evaluation | \(T(f)=f(x_0)\) | \(\mathcal H^\alpha([0,1]^d)\) | \(n^{-2\alpha/(2\alpha+d)}\) |
| quadratic functional | \(T(f)=\int f^2\) | Sobolev smoothness \(\alpha\) | \(n^{-1}\vee n^{-8\alpha/(4\alpha+d)}\) |
| density quadratic functional | \(T(p)=\int p^2\) | smooth density | similar elbow phenomenon |
| entropy of discrete distribution | \(H(p)=-\sum p_i\log p_i\) | alphabet size \(K\) | depends on \(K,n\); polynomial/log factors can be subtle |
| support size estimation | discrete distribution | alphabet size \(K\) | depends on \(K,n\), often logarithmic effects |

备注：

- \(a\vee b=\max(a,b)\)。在 risk rate 里，较大的项对应较慢、主导的误差。
- Quadratic functional 的 parametric/nonparametric elbow 通常发生在 \(\alpha=d/4\) 附近。

---

## 15. Robust minimax examples

在 Huber \(\epsilon\)-contamination 或 adversarial contamination 下，rate 经常是：

\[
\text{ordinary statistical rate}
+
\text{contamination penalty}.
\]

| 问题 | 模型 | 损失 | typical minimax rate |
|---|---|---|---|
| robust Gaussian mean | \(\epsilon\)-contamination | \(\ell_2^2\) | \(\frac{p}{n}+\epsilon^2\) |
| robust sparse mean | sparse mean + contamination | \(\ell_2^2\) | \(\frac{s\log(p/s)}{n}+\epsilon^2\) |
| robust covariance | contamination | operator / Frobenius | usual covariance rate + contamination term |
| robust sparse linear regression | sparse regression + contamination | prediction / parameter risk | sparse rate + contamination term |
| robust matrix completion | low-rank + sparse corruption | Frobenius-type risk | low-rank term + sparse-corruption term |

---

## 16. Bandits and sequential decision problems

这里的 minimax rate 通常是 regret rate。

| 问题 | 损失 | minimax regret rate |
|---|---|---|
| \(K\)-armed stochastic bandit | cumulative regret | \(\sqrt{Kn}\) |
| adversarial \(K\)-armed bandit | cumulative regret | \(\sqrt{Kn}\) |
| linear bandit, dimension \(d\) | cumulative regret | \(d\sqrt n\), up to logs |
| contextual bandit, finite policy class \(\Pi\) | cumulative regret | \(\sqrt{n\log|\Pi|}\) |
| nonparametric bandit | \(\alpha\)-smooth reward in \(d\) dimensions | regret | \(n^{(\alpha+d)/(2\alpha+d)}\), up to logs |

备注：

- Bandit minimax rate 不是 estimation risk，而是 cumulative regret。
- Regret rate 越小越好；通常不会写成 \(1/n\) 形式。

---

## 17. Causal inference and treatment effect estimation

Causal inference 中 rate 取决于目标是 ATE、CATE 还是 policy value，也取决于 nuisance functions 的可估计性。

| 问题 | 条件 | 目标 / 损失 | typical rate |
|---|---|---|---|
| randomized trial ATE | finite variance | squared error | \(1/n\) |
| observational ATE | overlap + sufficiently good nuisance estimation | squared error | \(1/n\) possible |
| ATE with slow nuisance estimation | doubly robust estimator | MSE | nuisance product term + \(1/n\) |
| CATE estimation | \(\tau(x)\in\mathcal H^\alpha([0,1]^d)\) | \(L_2^2\) | \(n^{-2\alpha/(2\alpha+d)}\) |
| policy learning, finite class | class complexity \(V\) | regret | \(\sqrt{V/n}\) |
| policy learning with margin | margin condition | regret | faster classification-type rates |
| nonparametric IV | inverse problem | \(L_2^2\) | inverse-problem rate |

备注：

- ATE 可以是 root-\(n\) estimable，即 MSE \(1/n\)，即使 nuisance functions 是非参数的；关键是 Neyman orthogonality / doubly robust structure 和 nuisance rate 条件。
- CATE 作为函数估计通常回到非参数 rate。

---

## 18. Discrete distribution functional estimation

这一类的 rate 往往很 subtle，尤其在 alphabet size \(K\) 与 \(n\) 同时增长时。

| 问题 | 参数空间 | 损失 | typical behavior |
|---|---|---|---|
| distribution estimation | \(p\in\Delta^{K-1}\) | \(\ell_2^2\) | \(K/n\) |
| distribution estimation | \(p\in\Delta^{K-1}\) | \(\ell_1\) | \(\sqrt{K/n}\) |
| entropy estimation | alphabet size \(K\) | MSE | depends on \(K,n\); plug-in often suboptimal in large alphabet regimes |
| support size estimation | minimum mass assumptions | squared / relative error | depends on \(K,n\) and minimum mass |
| missing mass estimation | unseen probability mass | MSE | often \(1/n\)-type under standard iid sampling |

备注：

- Discrete functional estimation 的 minimax rate 经常有 polynomial approximation 和 bias correction 结构。
- 对 entropy/support size，最好在具体 \(K,n\) regime 下单独引用精确 theorem。

---

## 19. Quick reference table

| Problem class | Typical minimax rate shape |
|---|---|
| parametric \(k\)-dimensional estimation | \(k/n\) |
| regular scalar functional | \(1/n\) |
| nonparametric regression/density, smoothness \(\alpha\), dimension \(d\) | \(n^{-2\alpha/(2\alpha+d)}\) |
| nonparametric \(L_2\) error, not squared | \(n^{-\alpha/(2\alpha+d)}\) |
| derivative estimation, derivative order \(m\) | \(n^{-2(\alpha-m)/(2\alpha+d)}\) |
| sup-norm nonparametric error | \((n/\log n)^{-\alpha/(2\alpha+d)}\) |
| sparse high-dimensional estimation | \(s\log(p/s)/n\) |
| support known sparse model | \(s/n\) |
| weak \(\ell_q\)-sparse regression | \(R_q(\log p/n)^{1-q/2}\) |
| sparse additive model | \(s\log d/n+s\nu_n^2\) |
| low-rank matrix estimation | \(r(m_1+m_2)/n\) |
| matrix completion | \(r(m_1+m_2)\log m/n\), often up to logs |
| dense covariance, operator norm error | \(\sqrt{p/n}+p/n\) |
| sparse covariance, operator norm error | \(s_0(\log p/n)^{(1-q)/2}\) |
| mildly ill-posed inverse problem | \(n^{-2\alpha/(2\alpha+2\beta+d)}\) |
| severely ill-posed inverse problem | logarithmic rate |
| nonparametric testing separation | \(n^{-2\alpha/(4\alpha+d)}\) |
| plug-in classification under margin | \(n^{-\beta(1+\gamma)/(2\beta+d)}\) |
| graphon SBM estimation | \(\log k/n+k^2/n^2\) |
| stochastic bandit regret | \(\sqrt{Kn}\) |
| robust mean under \(\epsilon\)-contamination | \(p/n+\epsilon^2\) |

---

## 20. Practical cautions

### 20.1 Always specify the loss

The same model can have different minimax rates under different losses.

For covariance estimation:

\[
\text{operator norm}
\neq
\text{Frobenius norm}
\neq
\text{entrywise max norm}.
\]

For classification:

\[
\text{excess risk}
\neq
\text{parameter error}.
\]

For testing:

\[
\text{separation radius}
\neq
\text{estimation risk}.
\]

### 20.2 Distinguish error rate and squared risk rate

If

\[
\lVert\hat\theta-\theta\rVert_2
=
O_p(a_n),
\]

then under squared loss,

\[
\mathbb E\lVert\hat\theta-\theta\rVert_2^2
\asymp a_n^2.
\]

For example:

\[
\sqrt{\frac{s\log p}{n}}
\]

is an \(\ell_2\) error rate, while

\[
\frac{s\log p}{n}
\]

is the corresponding squared-risk rate.

### 20.3 Check whether log factors are exact

Many papers prove

\[
\text{upper bound}
\lesssim r_n \log n,
\]

and

\[
\text{lower bound}
\gtrsim r_n.
\]

Then the estimator is only minimax optimal **up to log factors**.

### 20.4 Check whether the rate is local, global, or adaptive

Some minimax rates are global over the entire parameter class. Others are local minimax rates or adaptive minimax rates over a scale of classes.

### 20.5 Check whether design conditions are part of the theorem

For high-dimensional regression, the rate

\[
\frac{s\log p}{n}
\]

usually requires design conditions such as restricted eigenvalue, compatibility, sparse eigenvalue, or Gaussian/sub-Gaussian design assumptions.

### 20.6 Check whether dimension is fixed or growing

The same symbolic rate may mean different things depending on whether \(p,d,K\) are fixed or allowed to grow with \(n\).

---

## 21. Reference anchors

The following sources are useful anchors for the examples above.

1. Donoho, Johnstone, Kerkyacharian and Picard. Wavelet shrinkage and minimax rates over Besov spaces.
2. Tsybakov. Introduction to Nonparametric Estimation.
3. Yang and Barron. Information-theoretic determination of minimax rates of convergence.
4. Raskutti, Wainwright and Yu. Minimax rates of estimation for high-dimensional linear regression over \(\ell_q\)-balls.
5. Raskutti, Wainwright and Yu. Minimax-optimal rates for sparse additive models over kernel classes.
6. Cai and Zhou. Optimal rates of convergence for sparse covariance matrix estimation.
7. Cai, Zhang and Zhou. Optimal rates of convergence for covariance matrix estimation.
8. Koltchinskii, Lounici and Tsybakov. Nuclear-norm penalization and optimal rates for noisy low-rank matrix completion.
9. Audibert and Tsybakov. Fast learning rates for plug-in classifiers.
10. Gao, Lu and Zhou. Rate-optimal graphon estimation.
11. Gao and Ma. Minimax rates in network analysis.
12. Carpentier, Collier, Comminges, Tsybakov and Wang. Minimax rate of testing in sparse linear regression.
13. Ingster and Suslina. Nonparametric goodness-of-fit testing and signal detection.
14. Cai and Low. Minimax estimation of linear and nonlinear functionals.
