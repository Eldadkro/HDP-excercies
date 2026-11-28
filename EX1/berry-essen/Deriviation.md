# Exponential sampling

## 1. Generate independent exponential random variables

We want to write a function that generates $n$ independent and identically distributed (i.i.d.) random variables

$$
X_1, \ldots, X_n \sim \operatorname{Exp}(\lambda),
$$

where $\lambda > 0$ is the **rate parameter**. For the current experiment, we use $\lambda = 1$.

The probability density function is

$$
f_X(x) =
\begin{cases}
\lambda e^{-\lambda x}, & x \ge 0, \\
0, & x < 0.
\end{cases}
$$

For $\lambda = 1$, this reduces to $f_X(x) = e^{-x}$ for $x \ge 0$. The population mean and variance are

$$
\mathbb{E}[X_i] = \frac{1}{\lambda},
\qquad
\operatorname{Var}(X_i) = \frac{1}{\lambda^2}.
$$

### Function inputs and outputs

**Inputs:**
- $n$: the number of samples (a positive integer).
- $\lambda$: the rate parameter (positive; set to $1$ for this experiment).
- `seed`: an optional random seed, defaulting to `None`. Providing a specific integer seed makes repeated calls with the same inputs reproducible; leaving it as `None` initializes the generator using fresh system entropy.

**Outputs:**
- The vector of samples $(X_1, \ldots, X_n)$.
- Their empirical mean,

$$
\overline{X}_n = \frac{1}{n}\sum_{i=1}^{n} X_i.
$$

### NumPy implementation note

Initialize the generator with `rng = numpy.random.default_rng(seed)`. NumPy's exponential sampler takes a **scale** parameter, not a rate, so generate the samples with `rng.exponential(scale=1 / rate, size=n)`, where `rate` represents $\lambda$.

```python
import numpy as np


def sample_exponential(n, rate=1.0, seed=None):
    rng = np.random.default_rng(seed)
    samples = rng.exponential(scale=1 / rate, size=n)
    return samples, samples.mean()
```

Use `sample_exponential(n, seed=42)` for reproducible samples, or `sample_exponential(n)` for a fresh random initialization. For reported experiments, supply an explicit seed so the results can be reproduced.


## 1.5 plot for multiple n 

1) we want to repeat the experiment above, were we draw exp rvs 
2) we want to do that with n=10:100:10 (from 10 to 100 with jumps of 10, 100 included)
3) we want to create a histogram for each, 
we want to save a markdown with a table of the empirical avarage for each n.
 
4) in addition we want to plot a scatter of the emerical avarage for each n 


## 2. multiple repeats 


1) now we want to repeat (1.5) M = 10^5 times for each n, collect all the results into csv (dont fix the seed so it will be random)
2) collect the empirial avarages for each n, calculate its standard deviation and mean, plot for each n its histogram for the empirical means and write on the plot the mean and std 
3) for each n collect the M sample means, for each empirical avarage clculate the CLT $Z$-score
$$
Z_{n,j} =  \lambda\sqrt{n}\left(\overline{X}_{n,j} - \frac{1}{\lambda}\right),
\qquad j = 1, \ldots, M,
$$

plot the CDF of the Z score as a histogram.

### 2.1 Plot CDFs 

in a single axis plot the empirical CDF of $Z_n$ for each of the $n=10,20,...,100$ in addition plot the CDF of the standard normal distrabution denoted $\Phi(z)$ as reference.

## 3. Error plots

$$
\left|\Pr(Z_n \le z) - \Phi(z)\right| \le \frac{33}{4}\,\frac{\mathbb{E}\left[|X_i - \mu|^3\right]}{\sqrt{n}\,\sigma^3}.
$$

Based of the last experiment results, using the empirical probablility for $ \Pr(Z_n \le z)$
which we will denote $\hat{F}$ using the following equation:

$$
\widehat F_n(z)=
\frac{1}{M}\sum_{j=1}^{M}
\mathbf 1_{\{Z_n^{(j)}\leq z\}}.
$$

and calculate the kolmagorov distance:

$$
D_n = \sup_{z \in \mathbb{R}} \left| \widehat F_n(z) - \Phi(z) \right|,
$$

where $\Phi$ is the CDF of the standard normal distribution. In practice, the supremum is approximated by evaluating the difference over a grid of $z$ values (e.g. the sorted $Z$-scores) and taking the maximum. 

In addition we know that the sum of exponential RV is a gamma distrabuted random varaible. Specifically, if $X_1, \ldots, X_n \sim \operatorname{Exp}(\lambda)$ are i.i.d., then

$$
S_n = \sum_{i=1}^{n} X_i \sim \operatorname{Gamma}(n, \lambda),
$$

with shape parameter $k = n$ and rate parameter $\lambda$. Its probability density function is

$$
f_{S_n}(s) =
\begin{cases}
\dfrac{\lambda^{n} s^{\,n-1} e^{-\lambda s}}{\Gamma(n)}, & s \ge 0, \\[6pt]
0, & s < 0,
\end{cases}
$$

where $\Gamma(n) = (n-1)!$ for integer $n$. Equivalently, using the scale parameter $\theta = 1/\lambda$,

$$
f_{S_n}(s) =
\frac{s^{\,n-1} e^{-s/\theta}}{\theta^{n}\,\Gamma(n)},
\qquad s \ge 0.
$$

The mean and variance of $S_n$ are

$$
\mathbb{E}[S_n] = \frac{n}{\lambda},
\qquad
\operatorname{Var}(S_n) = \frac{n}{\lambda^2},
$$

which is consistent with $\mathbb{E}[S_n] = n\,\mathbb{E}[X_i]$ and $\operatorname{Var}(S_n) = n\,\operatorname{Var}(X_i)$.


then we can plot both the monte-cralo, numerical solution for the gamma distrabution both as a function of n

### 3.1 Plot the normal approximation error as a function of $n$

For each $n=10,20,\ldots,100$, compute two distances from the standard normal CDF: one from the simulations and one from the known Gamma law.

1. **Monte Carlo distance.** Reuse the $M=10^5$ standardized scores for each $n$ from Section 2. Sort them as $z_{(1)}\le\cdots\le z_{(M)}$. The empirical CDF jumps from $(j-1)/M$ to $j/M$ at each distinct score (assuming no ties). Checking both sides of the jumps gives the empirical distance without histogram bins:
   $$
   D_n^{\mathrm{MC}}=\max_{1\le j\le M}\max\left\{\frac{j}{M}-\Phi(z_{(j)}),\;\Phi(z_{(j)})-\frac{j-1}{M}\right\}.
   $$

2. **Gamma-based distance.** Since $Z_n=(\lambda S_n-n)/\sqrt n$ and $\lambda S_n\sim\operatorname{Gamma}(n,1)$, the population CDF is $F_n(z)=G_n(n+\sqrt n\,z)$, where $G_n$ is the unit-rate Gamma CDF with shape $n$ (zero for negative arguments). On a fine grid $\mathcal G$ (for example, from $-8$ to $8$ in steps of $0.001$), compute
   $$
   D_n^{\mathrm{Gamma,grid}}=\max_{z\in\mathcal G}\left|G_n(n+\sqrt n\,z)-\Phi(z)\right|.
   $$
   This uses the exact distribution, but the grid maximum is only a numerical approximation to the population supremum. Widen and refine the grid to check that the plotted values are stable.

3. **Plot and compare.** Put sample size $n$ on the horizontal axis and maximum absolute CDF difference on the vertical axis. Label the two curves “Monte Carlo ($M=10^5$)” and “Gamma (grid maximum).” Add the Section 3 Berry–Esseen bound as a dashed reference: $B_n=\tfrac{33}{4}(12/e-2)/\sqrt n$, using the exponential population moment $\mathbb E|X_i-\mu|^3/\sigma^3=12/e-2$. The bound applies to the population distance; the Monte Carlo curve also contains sampling error. 

The plot should be on a loglog scale, write on the plot the curve's slope and how far is it from the BE inequality ($O(\sqrt(n)$)

