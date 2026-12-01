"""Simulate each Bernoulli sample mean via its exact binomial count."""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
N, M = 1000, 100_000


def main():
    rng = np.random.default_rng(43)
    fig, ax = plt.subplots(figsize=(10, 4), layout='constrained')
    bins = np.arange(-.5, N + 5, 5) / N
    columns = []
    ps = [.1, .3, .5, .7, .9]
    for p in ps:
        means = rng.binomial(N, p, size=M) / N
        columns.append(means)
        ax.hist(means, bins=bins, density=True, histtype='stepfilled', alpha=.65, label=f'p = {p}')
        print(f'{p:.1f} {means.mean():.6f} {means.std(ddof=1):.6f} {np.sqrt(p*(1-p)/N):.6f}')
    (ROOT / 'data').mkdir(exist_ok=True)
    (ROOT / 'plots').mkdir(exist_ok=True)
    np.savetxt(ROOT / 'data/experiment_2_means.csv', np.column_stack(columns), delimiter=',',
               header=','.join(f'p={p}' for p in ps), comments='', fmt='%.3f')
    ax.set(title='2. Sampling distributions of Bernoulli means', xlabel='Sample mean', ylabel='Density', xlim=(0, 1))
    ax.legend()
    fig.savefig(ROOT / 'plots/experiment_2.png', dpi=160)


if __name__ == '__main__':
    main()
