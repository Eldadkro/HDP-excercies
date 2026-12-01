# 1. Law of large numbers: Bernoulli running mean

With $p=0.5$ and seed 42, the run produced 50,000,918 successes in 100,000,000 independent draws. The final running mean was **0.50000918**, or 0.00000918 above its expectation. The early fluctuations shrink as the prefix grows; this is one sample path illustrating the LLN.

![Bernoulli running mean versus prefix length, with a dotted line at 0.5](plots/experiment_1.png)

Every prefix mean was computed. For display, the line connects the last mean in each logarithmically spaced bin of prefix lengths; the shaded range preserves the smallest and largest means in each bin. [Plotted data](data/experiment_1_prefix.csv) · [Code](code/experiment_1.py)

# 2. Central limit theorem: Bernoulli sample means at five probabilities

For each $p$, we generated 100,000 independent sample means of size $n=1000$ (seed 43). Each trial drew a binomial success count and divided it by 1,000: this has exactly the same distribution as averaging 1,000 independent Bernoulli draws, without using a normal approximation.

![Five sampling distributions on a common sample-mean axis](plots/experiment_2.png)

| $p$ | Average of sample means | Observed SD | Theoretical SD |
|---:|---:|---:|---:|
| 0.1 | 0.100005 | 0.009527 | 0.009487 |
| 0.3 | 0.299989 | 0.014519 | 0.014491 |
| 0.5 | 0.500033 | 0.015854 | 0.015811 |
| 0.7 | 0.699974 | 0.014474 | 0.014491 |
| 0.9 | 0.899994 | 0.009477 | 0.009487 |

The histograms are approximately bell-shaped and centered near their respective $p$. Their widths follow $\sqrt{p(1-p)/1000}$: the distribution is widest at 0.5, and complementary probabilities have nearly equal observed spreads. [Trial means](data/experiment_2_means.csv) · [Code](code/experiment_2.py)

To reproduce both figures from this directory with NumPy and Matplotlib installed:

```sh
python code/experiment_1.py
python code/experiment_2.py
```
