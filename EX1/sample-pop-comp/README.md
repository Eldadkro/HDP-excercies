# instructions:
every experiment should be added with the title number of the experiment in a file called results.md
plots should be saved in direcotry plots and code in code etc..

## LLN (Law of Large Numbers)
Let $X_1, X_2, \dots$ be i.i.d. with $\mathbb{E}[X_i] = \mu$ and $\mathrm{Var}(X_i) = \sigma^2 < \infty$, and let $\bar{X}_n = \frac{1}{n}\sum_{i=1}^n X_i$. Then
$$
\bar{X}_n \xrightarrow{P} \mu \quad (\text{weak LLN}), \qquad \bar{X}_n \xrightarrow{a.s.} \mu \quad (\text{strong LLN}).
$$

where $\bar{X}_n$ is the sample average (empirical mean) of the first $n$ observations:
$$
\bar{X}_n = \frac{1}{n}\sum_{i=1}^n X_i.
$$

## CLT (Central Limit Theorem)
Under the same assumptions, with $\sigma^2 \in (0, \infty)$,
$$
\sqrt{n}\,\frac{\bar{X}_n - \mu}{\sigma} \xrightarrow{d} \mathcal{N}(0,1),
$$
i.e. $\bar{X}_n \approx \mathcal{N}\!\left(\mu, \frac{\sigma^2}{n}\right)$ for large $n$.

Here $\bar{X}_n$ is the sample average (empirical mean) of the first $n$ observations:
$$
\bar{X}_n = \frac{1}{n}\sum_{i=1}^n X_i.
$$

## Bernoulli RV 

For $X_i \sim \text{Ber}(p)$: $\mathbb{E}[X_i] = p$ and $\mathrm{Var}(X_i) = p(1-p)$.

#### Maximizing the Bernoulli variance
- On $[0,1]$, the argmin is $\{0,1\}$: the variance is zero at both endpoints and positive everywhere in between.
- On $(0,1)$, there is no argmin. The infimum is zero, approached as $p \to 0$ or $p \to 1$ but never attained.

Since $p(1-p)=\tfrac14-(p-\tfrac12)^2$, the critical point $p=\tfrac12$ is the maximum, not the minimum.




# 1. simulate LLM 
for a given $p$ 
let $X_i \sim \text{Ber}(p)$ lets draw $n=1\text{e}8$ such $X_i$ i.i.d

then I want to calcualte the avarage for each first $k = 1,...,n$ samples 
then I want to draw plot of graph where the x-axis is the k and the y axis the $\bar{X_k}$
and I want to draw dotted line over the $E[X_i]$.



# 2. simulate  CTL for benouli RV 
for a given $p = 0.1,0.3,...,0.9$ 
let $X_i \sim \text{Ber}(p)$ lets draw $n=1000$ such $X_i$ i.i.d

calcualte $\bar{X_n}$ and collect the results for each p, 

repeat the monte carlo experiment $M=10^5$ times and draw the histograms together on the same axis to understand how does the distrabution change when we change p 


