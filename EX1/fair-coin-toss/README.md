# fair coin tosses 
I want to generate $N=20$ fair coin tosses. ($p=\frac{1}{2}$)
The coin tosses are i.i.d.

lets say that $\{C_{i}\}_{i=1}^{20} $ are such coin tosses.
$$
C_{i} = \begin{cases}
0 &  \text{heads} \\
1 & tails
\end{cases}
\\ 
\mathbb{P}(C_{i} = x) = \begin{cases}
\frac{1}{2} & x=1 \\
\frac{1}{2} & x=0 
\end{cases}
$$ 
## Histogram of the sample mean

With exactly $k$ tails, the sample mean is $\bar C = k/20$. Each of the $2^{20}$ ordered sequences is equally likely, and $\binom{20}{k}$ of them have exactly $k$ tails. Thus each bar shows the exact probability $\mathbb{P}(\bar C = k/20) = \binom{20}{k}/2^{20}$, not a simulation estimate.

![Histogram of the 21 possible sample means, symmetric about 0.5](histogram.png)

## How many sequences have an average more than 0.1 away from 0.5?

**275,960 of the 1,048,576 sequences (about 26.32%).** With $k$ tails, the condition $|k/20 - 0.5| > 0.1$ is equivalent to $k < 8$ or $k > 12$. Exactly 8 or 12 tails gives a distance of exactly 0.1, so neither counts.

Swapping heads and tails pairs every sequence with at most 7 tails with one having at least 13 tails. The two groups therefore have the same size, giving a total of

$$
2\sum_{k=0}^{7}\binom{20}{k} = 2 \times 137{,}980 = 275{,}960.
$$

## Reproduce the histogram

To print one reproducible sample of 20 tosses and regenerate the histogram, run:

```sh
uv run --with matplotlib python fair_coin_toss.py
```

## deriviations:
$$
\bar{C} = \sum_{i=1}^{N} \frac{1_{\{C_{i} = 1\}}}{20}
$$

## Histogram 

% place the histogram here:
