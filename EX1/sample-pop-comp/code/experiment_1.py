"""Compute all Bernoulli prefix means; plot the range within each log-k bin."""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
N, P = 100_000_000, 0.5


def main():
    rng = np.random.default_rng(42)
    ends = np.unique(np.geomspace(1, N, 2000).round().astype(int))
    rows = []
    start = total = 0
    for end in ends:
        sums = total + np.cumsum(rng.random(end - start) < P)
        means = sums / np.arange(start + 1, end + 1)
        rows.append((end, means[-1], means.min(), means.max()))
        start, total = end, sums[-1]
    k, mean, low, high = np.array(rows).T
    (ROOT / 'data').mkdir(exist_ok=True)
    (ROOT / 'plots').mkdir(exist_ok=True)
    np.savetxt(ROOT / 'data/experiment_1_prefix.csv', rows, delimiter=',',
               header='k,mean,min_since_previous_k,max_since_previous_k', comments='',
               fmt=('%d', '%.12g', '%.12g', '%.12g'))
    fig, ax = plt.subplots(layout='constrained')
    ax.fill_between(k, low, high, alpha=.25, label='Within-bin range')
    ax.semilogx(k, mean, lw=1, label='Running mean (bin endpoints)')
    ax.axhline(P, color='black', ls=':', label='Expectation = 0.5')
    ax.set(xlabel='Prefix length k (log scale)', ylabel='Running mean', title='1. Bernoulli law of large numbers')
    ax.legend()
    fig.savefig(ROOT / 'plots/experiment_1.png', dpi=160)
    print(f'{total=} final mean={mean[-1]:.8f}')


if __name__ == '__main__':
    main()
