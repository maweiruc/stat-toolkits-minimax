# 统计里的 minimax rate 是什么样的结论

在统计里，**minimax rate** 通常是一类“最优收敛速度”的结论。它回答的问题是：

> 在某个模型类或参数空间中，无论真实分布有多难，任何估计方法在最坏情况下最多能做到多快？有没有一个估计量达到这个速度？

标准形式是：

\[
\inf_{\hat\theta} \sup_{\theta\in\Theta} 
\mathbb E_\theta L(\hat\theta,\theta)
\asymp r_n .
\]

这里：

- \(\Theta\)：参数空间或函数类；
- \(\hat\theta\)：所有可能的估计量；
- \(L(\hat\theta,\theta)\)：损失函数，比如平方误差；
- \(\sup_{\theta\in\Theta}\)：最坏情形风险；
- \(\inf_{\hat\theta}\)：在所有估计量中选最好的；
- \(r_n\)：minimax rate，也就是最优风险阶。

更完整的结论通常分成两个部分。

---

## 1. 上界：存在一个估计量能达到这个速度

证明存在某个估计量 \(\hat\theta\)，使得

\[
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\le C r_n .
\]

这说明：**我们至少能做到 \(r_n\) 这个速度**。

例如：

\[
\sup_{\theta\in\Theta}
\mathbb E_\theta \|\hat f - f\|_2^2
\le C n^{-2s/(2s+d)}.
\]

这叫 **minimax upper bound**。

---

## 2. 下界：任何估计量都不可能比这个速度更快

证明对任意估计量 \(\hat\theta\)，都有

\[
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\ge c r_n .
\]

或者写成

\[
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\ge c r_n .
\]

这说明：**没有任何估计量能在最坏情况下突破 \(r_n\) 这个速度**。

这叫 **minimax lower bound**。

---

## 3. 合起来就是 minimax rate

如果同时有

\[
c r_n
\le
\inf_{\hat\theta} \sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\le
C r_n,
\]

那么就说

\[
r_n
\]

是这个问题的 **minimax rate**。

也可以写作：

\[
\inf_{\hat\theta} \sup_{\theta\in\Theta}
\mathbb E_\theta L(\hat\theta,\theta)
\asymp r_n.
\]

意思是：最优估计风险的阶就是 \(r_n\)，常数因子不重要。

---

## 4. 一个简单例子：正态均值估计

假设

\[
X_1,\dots,X_n \sim N(\theta,1),
\]

估计 \(\theta\)，平方损失为

\[
L(\hat\theta,\theta)=(\hat\theta-\theta)^2.
\]

样本均值 \(\bar X\) 满足

\[
\mathbb E_\theta(\bar X-\theta)^2 = \frac{1}{n}.
\]

而且可以证明任何估计量的最坏风险也不可能比 \(1/n\) 更小一个阶。因此：

\[
\inf_{\hat\theta}
\sup_{\theta\in\Theta}
\mathbb E_\theta(\hat\theta-\theta)^2
\asymp \frac{1}{n}.
\]

所以这个问题在平方风险下的 minimax rate 是

\[
n^{-1}.
\]

如果说估计误差本身的速度，则是

\[
n^{-1/2}.
\]

这点要注意：**risk rate 和 estimator convergence rate 差一个平方**。

---

## 5. 非参数例子：函数估计

比如估计一个 \(d\) 维 \(s\)-阶光滑函数 \(f\)，在平方 \(L_2\) 风险下，典型 minimax rate 是

\[
n^{-2s/(2s+d)}.
\]

这个结论表达的是：

\[
\inf_{\hat f}
\sup_{f\in \mathcal H^s}
\mathbb E_f \|\hat f-f\|_2^2
\asymp
n^{-2s/(2s+d)}.
\]

这里 \(\mathcal H^s\) 可以是 Hölder class 或 Sobolev class。

这个速度体现了非参数估计的核心困难：

- 光滑度 \(s\) 越大，估计越容易，rate 越快；
- 维度 \(d\) 越大，估计越难，rate 越慢；
- 当 \(d\) 很大时，rate 变慢，这就是 curse of dimensionality。

---

## 6. 高维稀疏估计例子

在线性模型中，如果真实回归系数 \(\beta\in\mathbb R^p\) 是 \(s\)-稀疏的，典型平方预测误差或参数估计风险常出现：

\[
\frac{s\log p}{n}.
\]

例如可以有类似结论：

\[
\inf_{\hat\beta}
\sup_{\|\beta\|_0\le s}
\mathbb E_\beta \|\hat\beta-\beta\|_2^2
\asymp
\frac{s\log(p/s)}{n},
\]

具体形式取决于设计矩阵、噪声、损失函数和约束条件。

这里 \(\log p\) 反映模型选择难度，\(s\) 反映稀疏度。

---

## 7. minimax rate 的核心含义

一句话概括：

> minimax rate 是在给定模型类和损失函数下，最坏情形中任何统计方法都不能突破、同时又可以被某个方法达到的最优收敛速度。

它不是某个具体估计量的性质，而是一个**统计问题本身的难度刻画**。

例如：

\[
n^{-1}
\]

说明这是一个 parametric-rate 问题；

\[
n^{-2s/(2s+d)}
\]

说明这是一个 nonparametric-rate 问题；

\[
\frac{s\log p}{n}
\]

说明这是一个 high-dimensional sparse-rate 问题。

---

## 8. 常见表述方式

论文里常见的 minimax rate 结论大概长这样：

> We show that the minimax risk over the class \(\Theta\) under loss \(L\) satisfies  
> \[
> \inf_{\hat\theta}\sup_{\theta\in\Theta}
> \mathbb E_\theta L(\hat\theta,\theta)
> \asymp r_n.
> \]
> Therefore, the estimator \(\hat\theta\) is minimax optimal.

或者：

> The proposed estimator attains the minimax rate \(r_n\), up to logarithmic factors.

最后一句的意思是：差一个 \(\log n\) 或 \(\log p\) 因子，也算接近最优，但严格说不是 exact minimax optimal。
