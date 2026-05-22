# Minimax rate 证明指南

## 0. 什么是 minimax rate 结论

在统计里，minimax rate 通常是一类“最优收敛速度”的结论。标准形式是

\[
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\asymp r_n .
\]

其中：

- \(\Theta\)：参数空间或函数类；
- \(\hat\theta\)：所有可能的估计量；
- \(L(\hat\theta,\theta)\)：损失函数；
- \(\sup_{\theta\in\Theta}\)：最坏情形风险；
- \(\inf_{\hat\theta}\)：在所有估计量中选最好的；
- \(r_n\)：minimax rate，也就是最优风险阶。

证明 minimax rate 一般需要两个部分：

\[
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\le C r_n
\]

和

\[
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\ge c r_n.
\]

前者是 **upper bound**，后者是 **lower bound**。二者合起来得到

\[
c r_n
\le
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\le
C r_n.
\]

因此

\[
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\asymp r_n.
\]

---

## 1. Minimax proof 的总体结构

一篇完整的 minimax rate 证明通常包括以下步骤。

### Step 1：定义统计模型

明确观测数据：

\[
X_1,\dots,X_n \sim P_\theta,\quad \theta\in\Theta.
\]

或者回归模型：

\[
Y_i = f(X_i) + \varepsilon_i,\quad f\in\mathcal F.
\]

或者高维线性模型：

\[
Y = X\beta + \varepsilon,\quad \beta\in\Theta_s.
\]

需要首先提取：

1. 数据结构；
2. 参数或函数；
3. 参数空间；
4. 损失函数；
5. 风险定义；
6. 样本量 \(n\) 和维度 \(p,d,s\) 等如何变化。

### Step 2：定义 minimax risk

写成：

\[
R_n^*(\Theta,L)
=
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta).
\]

目标是证明：

\[
R_n^*(\Theta,L) \asymp r_n.
\]

这里 \(r_n\) 可能是：

\[
n^{-1},
\]

\[
n^{-2\alpha/(2\alpha+d)},
\]

\[
\frac{s\log(p/s)}{n},
\]

或者其他问题特定的 rate。

### Step 3：证明 upper bound

构造一个估计量 \(\hat\theta\)，然后证明：

\[
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\le C r_n.
\]

这一步通常是建设性的。常见做法：

1. 显式构造估计量；
2. 做 bias-variance decomposition；
3. 选择 tuning parameter；
4. 得到 uniform risk bound；
5. 证明该 bound 对所有 \(\theta\in\Theta\) 成立。

例如非参数函数估计里，经常有：

\[
\mathbb E\|\hat f-f\|_2^2
\le
C_1 h^{2\alpha}
+
C_2\frac{1}{nh^d}.
\]

第一项是 bias，第二项是 variance。选择

\[
h\asymp n^{-1/(2\alpha+d)}
\]

得到：

\[
\mathbb E\|\hat f-f\|_2^2
\le
C n^{-2\alpha/(2\alpha+d)}.
\]

这就是 upper bound。

### Step 4：证明 lower bound

证明任何估计量都不可能更好：

\[
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\ge c r_n.
\]

lower bound 的本质通常是：

> 在参数空间 \(\Theta\) 中构造一批彼此分离、但统计上难以区分的参数点。

也就是说，找出很多个 \(\theta_1,\dots,\theta_M\in\Theta\)，使得：

1. 它们在 loss 下相距足够远；
2. 但对应的数据分布 \(P_{\theta_j}\) 很接近；
3. 因此任何估计量都无法同时区分它们；
4. 所以最坏风险至少是某个量级。

---

## 2. Upper bound 怎么做

### 2.1 上界证明的基本模板

给定估计量 \(\hat\theta\)，证明：

\[
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\le C r_n.
\]

具体步骤：

1. 写出估计误差：
   \[
   \hat\theta-\theta.
   \]

2. 分解误差：
   \[
   \hat\theta-\theta
   =
   \text{bias term}
   +
   \text{stochastic term}
   +
   \text{approximation term}.
   \]

3. 分别控制每一项。

4. 得到一个带 tuning parameter 的 bound：
   \[
   \text{Risk}
   \le
   A_n(t)
   +
   B_n(t),
   \]
   其中 \(t\) 可能是 bandwidth、truncation level、regularization parameter、series dimension 等。

5. 选择最优 tuning parameter：
   \[
   t=t_n.
   \]

6. 得到：
   \[
   \sup_{\theta\in\Theta}
   \mathbb E_\theta L(\hat\theta,\theta)
   \le C r_n.
   \]

### 2.2 常见上界技巧

#### 非参数光滑函数估计

典型分解：

\[
\text{Risk}
\lesssim
\text{bias}^2 + \text{variance}.
\]

例如：

\[
\text{bias}^2 \asymp h^{2\alpha},
\]

\[
\text{variance} \asymp \frac{1}{nh^d}.
\]

平衡二者：

\[
h^{2\alpha}
\asymp
\frac{1}{nh^d}.
\]

解得：

\[
h\asymp n^{-1/(2\alpha+d)}.
\]

于是：

\[
r_n
=
n^{-2\alpha/(2\alpha+d)}.
\]

#### Series / sieve estimator

如果用 \(K\) 个基函数近似函数 \(f\)，通常有：

\[
\text{Risk}
\lesssim
K^{-2\alpha/d}+\frac{K}{n}.
\]

其中：

- \(K^{-2\alpha/d}\)：approximation error；
- \(K/n\)：estimation error。

平衡：

\[
K^{-2\alpha/d}
\asymp
\frac{K}{n}.
\]

得到：

\[
K\asymp n^{d/(2\alpha+d)}.
\]

于是：

\[
r_n
=
n^{-2\alpha/(2\alpha+d)}.
\]

#### 高维稀疏线性模型

模型：

\[
Y = X\beta+\varepsilon,\quad \|\beta\|_0\le s.
\]

常见目标：

\[
\|\hat\beta-\beta\|_2^2
\]

或者 prediction risk：

\[
\frac{1}{n}\|X(\hat\beta-\beta)\|_2^2.
\]

使用 Lasso 时，一般要证明：

1. score bound：
   \[
   \left\|\frac{1}{n}X^\top\varepsilon\right\|_\infty
   \lesssim
   \sqrt{\frac{\log p}{n}}.
   \]

2. 选择：
   \[
   \lambda\asymp \sqrt{\frac{\log p}{n}}.
   \]

3. 使用 restricted eigenvalue / compatibility condition。

4. 得到：
   \[
   \|\hat\beta-\beta\|_2^2
   \lesssim
   \frac{s\log p}{n}.
   \]

更精确时可能是：

\[
\frac{s\log(p/s)}{n}.
\]

### 2.3 上界证明需要注意什么

一个常见错误是只证明：

\[
\mathbb E_{\theta_0}L(\hat\theta,\theta_0)
\le C r_n.
\]

这不是 minimax upper bound。必须证明：

\[
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\le C r_n.
\]

也就是说，bound 要对整个参数空间 uniform 成立。

---

## 3. Lower bound 怎么做

lower bound 的核心思路是把估计问题转化成 testing problem。

直觉是：

> 如果存在两个或很多个参数值，它们对应的分布很难区分，但参数本身相距很远，那么任何估计量都不可能太准。

常用工具有：

1. Le Cam two-point method；
2. Fano’s inequality；
3. Assouad’s lemma；
4. Bayesian lower bound；
5. constrained risk inequality；
6. modulus of continuity method。

最常用的是前三个。

---

## 4. Le Cam two-point method

### 4.1 适用场景

Le Cam 方法适合：

- parametric lower bound；
- 两个局部 alternatives；
- 证明 \(n^{-1}\) 或 \(n^{-1/2}\) 类型速度；
- 简单问题的 minimax lower bound；
- testing between two hypotheses。

### 4.2 基本思想

选两个参数点：

\[
\theta_0,\theta_1\in\Theta.
\]

要求：

1. 它们在 loss 下分离：
   \[
   d(\theta_0,\theta_1)\ge 2\delta.
   \]

2. 但对应分布接近：
   \[
   D(P_{\theta_0}^{(n)},P_{\theta_1}^{(n)})
   \le c.
   \]

这里 \(D\) 可以是 KL divergence、total variation、Hellinger distance 等。

然后可以推出：

\[
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta d^2(\hat\theta,\theta)
\gtrsim
\delta^2.
\]

### 4.3 Le Cam 的证明步骤

1. 选择两个点：
   \[
   \theta_0,\theta_1\in\Theta.
   \]

2. 计算距离：
   \[
   d(\theta_0,\theta_1).
   \]

3. 令：
   \[
   d(\theta_0,\theta_1)\asymp \delta_n.
   \]

4. 计算 KL：
   \[
   KL(P_{\theta_0}^{(n)},P_{\theta_1}^{(n)}).
   \]

5. 选择 \(\delta_n\)，使得 KL 被常数控制。

6. 得到 lower bound：
   \[
   R_n^*\gtrsim \delta_n^2.
   \]

### 4.4 正态均值例子

设：

\[
X_i\sim N(\theta,1).
\]

取：

\[
\theta_0=0,\quad \theta_1=\delta.
\]

两个样本分布之间的 KL 是：

\[
KL(P_{\theta_0}^{(n)},P_{\theta_1}^{(n)})
=
\frac{n\delta^2}{2}.
\]

为了让 KL 是常数，取：

\[
\delta\asymp n^{-1/2}.
\]

平方损失下：

\[
\delta^2\asymp n^{-1}.
\]

所以：

\[
R_n^*
\gtrsim
n^{-1}.
\]

再用样本均值证明 upper bound：

\[
R_n^*
\lesssim
n^{-1}.
\]

因此：

\[
R_n^*\asymp n^{-1}.
\]

---

## 5. Fano’s inequality

### 5.1 适用场景

Fano 方法适合：

- 非参数估计；
- 高维稀疏估计；
- model selection；
- classification of many alternatives；
- packing number 较大的问题。

Fano 通常比 Le Cam 更适合证明复杂参数空间的 lower bound。

### 5.2 基本思想

构造很多个参数点：

\[
\theta_1,\dots,\theta_M\in\Theta.
\]

要求：

1. pairwise separation：
   \[
   d(\theta_j,\theta_k)\ge 2\delta,\quad j\neq k.
   \]

2. average KL 不太大：
   \[
   \frac{1}{M^2}\sum_{j,k}
   KL(P_{\theta_j}^{(n)},P_{\theta_k}^{(n)})
   \le
   \alpha \log M,
   \]
   其中 \(0<\alpha<1\)。

那么可以推出：

\[
R_n^*
\gtrsim
\delta^2.
\]

### 5.3 Fano lower bound 的证明步骤

1. 在参数空间 \(\Theta\) 中构造 packing set：
   \[
   \{\theta_1,\dots,\theta_M\}.
   \]

2. 证明所有点都属于 \(\Theta\)。

3. 证明 pairwise separation：
   \[
   d(\theta_j,\theta_k)\ge 2\delta_n.
   \]

4. 计算或上界 KL：
   \[
   KL(P_{\theta_j}^{(n)},P_{\theta_k}^{(n)}).
   \]

5. 选择构造参数，比如 amplitude、bandwidth、sparsity level，使得：
   \[
   KL\lesssim \log M.
   \]

6. 应用 Fano inequality。

7. 得到：
   \[
   R_n^*\gtrsim \delta_n^2.
   \]

### 5.4 Fano 的关键：packing set

lower bound 的难点通常不是 Fano 本身，而是构造合适的 packing set。

#### 非参数函数估计

用 bump functions：

\[
f_\omega(x)
=
a\sum_{j=1}^m \omega_j \phi_j(x),
\quad
\omega_j\in\{0,1\}.
\]

其中：

- \(m\)：bump 的数量；
- \(a\)：bump 的高度；
- \(\phi_j\)：局部 bump；
- \(\omega\)：二进制编码。

通过 Varshamov-Gilbert lemma 选出一组 \(\omega^1,\dots,\omega^M\)，使得它们 Hamming distance 足够大。

#### 高维稀疏估计

构造：

\[
\beta_\omega
=
a\omega,
\quad
\omega\in\{0,1\}^p,\quad \|\omega\|_0=s.
\]

选择一组稀疏向量，使得：

\[
\|\omega-\omega'\|_0\gtrsim s.
\]

于是：

\[
\|\beta_\omega-\beta_{\omega'}\|_2^2
\gtrsim
a^2 s.
\]

再让 KL 不超过 \(\log M\)，得到：

\[
a^2 \asymp \frac{\log(p/s)}{n}.
\]

因此：

\[
\|\beta_\omega-\beta_{\omega'}\|_2^2
\gtrsim
\frac{s\log(p/s)}{n}.
\]

这就是 sparse linear model 的典型 lower bound。

---

## 6. Assouad’s lemma

### 6.1 适用场景

Assouad 方法适合参数空间具有 hypercube 结构的问题。

典型形式：

\[
\theta_\omega,\quad \omega\in\{0,1\}^m.
\]

其中每一个 bit 控制一个局部 bump、一个坐标或一个子问题。

Assouad 很适合证明：

- 非参数函数估计 lower bound；
- density estimation lower bound；
- sequence model lower bound；
- 坐标可分的估计问题。

### 6.2 基本思想

构造一个 \(m\)-维 hypercube：

\[
\{\theta_\omega:\omega\in\{0,1\}^m\}.
\]

要求：

1. loss 可以下界为 Hamming distance：
   \[
   d^2(\theta_\omega,\theta_{\omega'})
   \gtrsim
   \delta^2 H(\omega,\omega').
   \]

2. 只差一个 bit 的两个分布很接近：
   \[
   KL(P_{\theta_\omega}^{(n)},P_{\theta_{\omega'}}^{(n)})
   \le c,
   \]
   whenever \(H(\omega,\omega')=1\)。

则可以得到：

\[
R_n^*
\gtrsim
m\delta^2.
\]

### 6.3 Assouad proof template

1. 构造：
   \[
   \theta_\omega,\quad \omega\in\{0,1\}^m.
   \]

2. 验证：
   \[
   \theta_\omega\in\Theta.
   \]

3. 证明 loss-Hamming relation：
   \[
   L(\theta_\omega,\theta_{\omega'})
   \ge
   c\delta^2 H(\omega,\omega').
   \]

4. 对相邻 vertices 计算 KL 或 Hellinger：
   \[
   KL(P_{\theta_\omega}^{(n)},P_{\theta_{\omega'}}^{(n)})
   \le c.
   \]

5. 应用 Assouad：

   \[
   R_n^*
   \gtrsim
   m\delta^2.
   \]

6. 选择 \(m,\delta\)，使得参数空间约束和 KL 约束同时满足。

---

## 7. Lower bound 构造的核心原则

### 7.1 参数点要“远”

必须保证：

\[
L(\theta_j,\theta_k)
\]

足够大。否则即使分布难区分，也不能推出大的 estimation error。

### 7.2 分布要“近”

必须保证：

\[
KL(P_{\theta_j}^{(n)},P_{\theta_k}^{(n)})
\]

不要太大。如果 KL 很大，说明数据可以轻易区分这些参数点，lower bound 就失败。

### 7.3 参数点必须属于参数空间

这是最容易出错的地方。

例如如果 \(\Theta\) 是 Hölder ball：

\[
\mathcal H^\alpha(L),
\]

你构造的 bump functions 必须满足：

\[
\|f\|_{\mathcal H^\alpha}\le L.
\]

如果 \(\Theta\) 是稀疏集合：

\[
\|\beta\|_0\le s,
\]

你构造的 \(\beta_\omega\) 必须严格满足 sparsity constraint。

### 7.4 lower bound 的 rate 来自“平衡”

lower bound 里通常也有一个平衡条件。

例如非参数回归：

- bump width: \(h\)；
- bump height: \(a\)；
- smoothness constraint gives:
  \[
  a\lesssim h^\alpha.
  \]
- number of bumps:
  \[
  m\asymp h^{-d}.
  \]
- KL constraint usually gives:
  \[
  n a^2 h^d \lesssim 1.
  \]

令：

\[
a\asymp h^\alpha.
\]

KL 条件变成：

\[
n h^{2\alpha+d}\lesssim 1.
\]

所以：

\[
h\asymp n^{-1/(2\alpha+d)}.
\]

risk 下界：

\[
a^2
\asymp h^{2\alpha}
\asymp n^{-2\alpha/(2\alpha+d)}.
\]

这就是非参数 rate 的来源。

---

## 8. Coding agent 可执行证明流程

### Task: Prove a minimax rate

Given a statistical model, parameter space \(\Theta\), loss \(L\), and candidate rate \(r_n\), prove:

\[
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\asymp r_n.
\]

### Part A: Formalize the problem

1. Identify the observation model \(P_\theta^{(n)}\).
2. Define the parameter space \(\Theta\).
3. Define the target parameter \(\theta\) or functional \(T(\theta)\).
4. Define the loss \(L\).
5. Define the minimax risk:
   \[
   R_n^*=\inf_{\hat\theta}\sup_{\theta\in\Theta}\mathbb E_\theta L(\hat\theta,\theta).
   \]
6. State the candidate rate \(r_n\).

### Part B: Prove the upper bound

1. Choose a concrete estimator \(\hat\theta\).
2. Derive an error decomposition.
3. Bound each error term uniformly over \(\Theta\).
4. If tuning parameters exist, derive the optimal choice.
5. Show:
   \[
   \sup_{\theta\in\Theta}
   \mathbb E_\theta L(\hat\theta,\theta)
   \le C r_n.
   \]
6. Clearly state all assumptions needed for the upper bound.

### Part C: Prove the lower bound

1. Decide which lower bound tool to use:
   - Le Cam for two-point alternatives；
   - Fano for large packing sets；
   - Assouad for hypercube constructions；
   - Bayesian or modulus methods for functionals and nonregular problems。

2. Construct a finite subset:
   \[
   \Theta_0=\{\theta_1,\dots,\theta_M\}\subset\Theta.
   \]

3. Verify membership:
   \[
   \theta_j\in\Theta.
   \]

4. Prove separation:
   \[
   L(\theta_j,\theta_k)\ge c\delta_n^2.
   \]

5. Compute statistical distance:
   \[
   KL(P_{\theta_j}^{(n)},P_{\theta_k}^{(n)}),
   \]
   or Hellinger / total variation distance.

6. Tune construction parameters so that the distributions remain hard to distinguish.

7. Apply Le Cam, Fano, or Assouad.

8. Conclude:
   \[
   R_n^*
   \ge c r_n.
   \]

### Part D: Combine upper and lower bounds

Once both sides are proved:

\[
R_n^*
\le C r_n
\]

and

\[
R_n^*
\ge c r_n,
\]

conclude:

\[
R_n^*\asymp r_n.
\]

If the estimator attains this rate, state:

> The estimator \(\hat\theta\) is minimax rate-optimal over \(\Theta\) under loss \(L\).

---

## 9. How to choose the lower bound method

### Use Le Cam when

- only two alternatives are enough；
- the problem is parametric or local；
- the expected rate is \(n^{-1}\) under squared loss；
- you can compute KL easily。

Typical result:

\[
R_n^*\gtrsim n^{-1}.
\]

### Use Fano when

- the parameter space is large；
- you need a packing argument；
- the rate contains \(\log M\), \(\log p\), or entropy terms；
- high-dimensional sparse models are involved。

Typical result:

\[
R_n^*\gtrsim \frac{s\log(p/s)}{n}.
\]

### Use Assouad when

- the parameter space can be represented as a hypercube；
- each coordinate contributes independently to the risk；
- the loss decomposes across coordinates or local bumps。

Typical result:

\[
R_n^*\gtrsim m\delta^2.
\]

---

## 10. Common examples of minimax rates

### 10.1 Parametric mean estimation

Model:

\[
X_i\sim N(\theta,\sigma^2).
\]

Loss:

\[
(\hat\theta-\theta)^2.
\]

Rate:

\[
R_n^*\asymp \frac{1}{n}.
\]

Estimator convergence rate:

\[
|\hat\theta-\theta|=O_p(n^{-1/2}).
\]

Risk rate:

\[
n^{-1}.
\]

### 10.2 Nonparametric regression

Model:

\[
Y_i=f(X_i)+\varepsilon_i,
\quad f\in\mathcal H^\alpha([0,1]^d).
\]

Loss:

\[
\|\hat f-f\|_2^2.
\]

Rate:

\[
R_n^*
\asymp
n^{-2\alpha/(2\alpha+d)}.
\]

### 10.3 Density estimation

For density \(p\) in a Hölder class:

\[
p\in\mathcal H^\alpha([0,1]^d),
\]

under integrated squared error:

\[
\|\hat p-p\|_2^2,
\]

typical rate:

\[
n^{-2\alpha/(2\alpha+d)}.
\]

### 10.4 High-dimensional sparse linear regression

Model:

\[
Y=X\beta+\varepsilon,
\quad \|\beta\|_0\le s.
\]

Typical squared \(\ell_2\) rate:

\[
R_n^*
\asymp
\frac{s\log(p/s)}{n}.
\]

For prediction error, the rate is often also of order:

\[
\frac{s\log(p/s)}{n},
\]

under appropriate design conditions.

### 10.5 Sparse normal means

Model:

\[
Y_j=\theta_j+\varepsilon_j,\quad j=1,\dots,p,
\]

with

\[
\|\theta\|_0\le s.
\]

Squared \(\ell_2\) minimax rate:

\[
s\log(p/s).
\]

If each coordinate is observed with noise variance \(1/n\), then the rate becomes:

\[
\frac{s\log(p/s)}{n}.
\]

---

## 11. A concrete nonparametric proof skeleton

Suppose：

\[
Y_i=f(X_i)+\varepsilon_i,
\quad f\in\mathcal H^\alpha([0,1]^d),
\]

and we want to show:

\[
R_n^*
\asymp
n^{-2\alpha/(2\alpha+d)}.
\]

### Upper bound

Use kernel or local polynomial estimator.

Risk decomposition:

\[
\mathbb E\|\hat f-f\|_2^2
\lesssim
h^{2\alpha}+\frac{1}{nh^d}.
\]

Choose:

\[
h\asymp n^{-1/(2\alpha+d)}.
\]

Then:

\[
\mathbb E\|\hat f-f\|_2^2
\lesssim
n^{-2\alpha/(2\alpha+d)}.
\]

Therefore:

\[
R_n^*
\lesssim
n^{-2\alpha/(2\alpha+d)}.
\]

### Lower bound

Construct bump functions.

Let \(\phi\) be a smooth compactly supported function.

Partition \([0,1]^d\) into \(m\asymp h^{-d}\) small cubes.

Define:

\[
f_\omega(x)
=
a\sum_{j=1}^m \omega_j \phi_j(x),
\quad
\omega\in\{0,1\}^m.
\]

Choose:

\[
a\asymp h^\alpha.
\]

This ensures:

\[
f_\omega\in\mathcal H^\alpha.
\]

For neighboring \(\omega,\omega'\), compute KL:

\[
KL(P_{f_\omega}^{(n)},P_{f_{\omega'}}^{(n)})
\asymp
n a^2 h^d.
\]

Require:

\[
n a^2 h^d \lesssim 1.
\]

Substitute \(a=h^\alpha\):

\[
n h^{2\alpha+d}\lesssim 1.
\]

Thus choose:

\[
h\asymp n^{-1/(2\alpha+d)}.
\]

Then:

\[
a^2\asymp h^{2\alpha}
\asymp
n^{-2\alpha/(2\alpha+d)}.
\]

Using Assouad or Fano gives:

\[
R_n^*
\gtrsim
n^{-2\alpha/(2\alpha+d)}.
\]

Combine upper and lower bounds:

\[
R_n^*
\asymp
n^{-2\alpha/(2\alpha+d)}.
\]

---

## 12. Common mistakes to avoid

### Mistake 1：只证明 upper bound

很多文章或草稿只证明某个估计量满足：

\[
\mathbb E L(\hat\theta,\theta)\le C r_n.
\]

这只能说明这个 estimator 有这个 rate，不能说明 minimax optimal。

要证明 minimax rate，必须还有 lower bound。

### Mistake 2：lower bound 的参数点不在参数空间内

构造 alternatives 时必须逐一验证：

\[
\theta_j\in\Theta.
\]

例如：

- Hölder norm 是否有界；
- density 是否非负且积分为 1；
- covariance matrix 是否 positive definite；
- sparse vector 是否满足 \(\|\beta\|_0\le s\)；
- low-rank matrix 是否满足 rank constraint；
- boundedness condition 是否满足。

### Mistake 3：只看参数距离，不看分布距离

lower bound 要同时满足：

\[
d(\theta_j,\theta_k)\text{ large}
\]

和

\[
KL(P_{\theta_j}^{(n)},P_{\theta_k}^{(n)})\text{ small}.
\]

只构造相距很远的参数点是不够的。

### Mistake 4：KL 忘记乘以 \(n\)

如果 observations 独立同分布：

\[
P_\theta^{(n)}=\prod_{i=1}^n P_\theta,
\]

则：

\[
KL(P_\theta^{(n)},P_{\theta'}^{(n)})
=
n KL(P_\theta,P_{\theta'}).
\]

这个 \(n\) 经常决定 rate。

### Mistake 5：risk rate 和 estimator rate 混淆

如果 loss 是平方损失：

\[
L(\hat\theta,\theta)=(\hat\theta-\theta)^2,
\]

那么 risk rate 是 estimator error rate 的平方。

例如：

\[
|\hat\theta-\theta|=O_p(n^{-1/2})
\]

对应：

\[
\mathbb E(\hat\theta-\theta)^2=O(n^{-1}).
\]

所以 minimax risk rate 是：

\[
n^{-1},
\]

不是：

\[
n^{-1/2}.
\]

### Mistake 6：忽略 logarithmic factor

有时上界是：

\[
r_n\log n,
\]

下界是：

\[
r_n.
\]

这只能说 estimator is minimax optimal up to a logarithmic factor。

不能严格说：

\[
R_n^*\asymp r_n\log n
\]

除非 lower bound 也有同样的 log factor。

---

## 13. 给 coding agent 的简短版 prompt

可以直接这样给 coding agent：

```text
I want to prove the minimax rate for the given statistical estimation problem. Please proceed as follows:

(1) Formalize the observation model, parameter space, target parameter, loss function, and minimax risk.

(2) Identify the conjectured minimax rate r_n.

(3) Prove the upper bound by constructing an estimator and deriving a uniform risk bound over the parameter space. Include the bias-variance or approximation-estimation decomposition and optimize all tuning parameters.

(4) Prove the lower bound using an appropriate method: Le Cam for two-point alternatives, Fano for packing sets, or Assouad for hypercube constructions. Explicitly construct the alternatives, verify they belong to the parameter space, compute pairwise separation under the loss, compute or bound KL/Hellinger/TV distance between the induced distributions, tune construction parameters, and apply the chosen inequality.

(5) Combine the upper and lower bounds to conclude R_n^*(Theta,L) \asymp r_n.

(6) Check carefully whether the final result is an exact minimax rate or minimax optimal only up to logarithmic factors.
```

---

## 14. 更强一点的 coding agent prompt

```text
Prove a minimax rate for the following statistical problem. Do not only prove the convergence rate of a proposed estimator. You must prove both the minimax upper and lower bounds.

First define

R_n^*(Theta,L)=inf_{\hat theta} sup_{\theta in Theta} E_theta L(\hat theta,theta).

For the upper bound, construct an explicit estimator \hat theta, derive a risk decomposition, control all terms uniformly over Theta, optimize tuning parameters, and prove

R_n^*(Theta,L) <= C r_n.

For the lower bound, choose the most appropriate tool among Le Cam, Fano, and Assouad. Construct a finite subset of the parameter space. Verify membership in Theta. Prove separation under the loss. Compute KL, total variation, or Hellinger distances between the induced distributions. Tune the construction so that the alternatives are statistically indistinguishable but well separated. Then prove

R_n^*(Theta,L) >= c r_n.

Finally conclude

R_n^*(Theta,L) \asymp r_n.

Explicitly list all assumptions, constants, tuning parameters, and whether the result is exact or only up to logarithmic factors.
```

---

## 15. 最重要的一句话

minimax rate 证明的核心不是“找一个好的估计量”，而是同时证明：

\[
\text{有方法能做到 } r_n
\]

以及

\[
\text{没有任何方法能优于 } r_n.
\]

前者靠 estimator construction，后者靠 testing lower bound。真正的 minimax optimality 来自这两个方向的匹配。
