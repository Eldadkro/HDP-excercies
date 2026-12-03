![Lemma 8.8](file:///Users/eldadkro/Library/Application%20Support/Code/User/workspaceStorage/vscode-chat-images/image-1796314962222.png)

**Lemma 8.8 — Bernstein's Inequality**

Let $X_1, \dots, X_n$ be independent sub-exponential random variables with $E[X_i] = 0$. Then for every $t \ge 0$:

$$P\left(\left|\sum X_i\right| \ge t\right) \le 2\exp\left(-C \cdot \min\left(\frac{t^2}{\sum \|X_i\|_{\psi_1}^2}, \frac{t}{\max \|X_i\|_{\psi_1}}\right)\right)$$




## lemma 9,8 

**Lemma 9.8**

Let $X_1, \dots, X_N$ be independent, mean-zero ($E[X_i] = 0$), sub-exponential random variables. Then for every $t \ge 0$:

$$P\left(\left|\frac{1}{N}\sum_{i=1}^{N} X_i\right| \ge t\right) \le 2\exp\left(-cN \cdot \min\left(\frac{t^2}{\|X_i\|_{\psi_1}^2}, \frac{t}{\max_i \|X_i\|_{\psi_1}}\right)\right)$$

If in addition $|X_i| \le K$ and $E[X_i^2] = \sigma^2$, then it also holds that:

$$P\left(\left|\sum_{i=1}^{N} X_i\right| \ge t\right) \le 2\exp\left(-\frac{t^2/2}{\sigma^2 + Kt/3}\right)$$


## excercise

## **Exercise 2.8.5 — A bound on MGF**

Let $X$ be a random variable satisfying

$$\mathbb{E}[X]=0,\qquad |X|\leq K \quad \text{a.s.}$$

Prove that its moment-generating function satisfies

$$\boxed{\mathbb{E}\left[e^{\lambda X}\right] \leq \exp\left(g(\lambda)\,\mathbb{E}\left[X^2\right]\right)}$$

where

$$g(\lambda)=\frac{\lambda^2/2}{1-|\lambda|K/3},$$

provided that

$$|\lambda|<\frac{3}{K}.$$

