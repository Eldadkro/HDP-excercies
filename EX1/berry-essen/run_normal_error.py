"""Section 3.1. Run with: uv run python run_normal_error.py"""
from math import erfc, sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from run_multiple_repeats import RATE, REPETITIONS, SAMPLE_SIZES


def normal_cdf(z):
    return np.fromiter((0.5 * erfc(-x / sqrt(2)) for x in z), float, count=len(z))


def gamma_distance(n, z, phi):
    # Integer shape: Gamma CDF = 1 - exp(-x) * sum_{k=0}^{n-1} x^k/k!.
    x = np.maximum(n + np.sqrt(n) * z, 0)
    term = np.exp(-x)
    survival = term.copy()
    for k in range(1, n):
        term *= x / k
        survival += term
    return np.max(np.abs((1 - survival) - phi))


def main():
    sizes = np.array(SAMPLE_SIZES)
    labels, scores = np.loadtxt('data/section_2_sample_means.csv', delimiter=',',
                                skiprows=1, usecols=(0, 3), unpack=True)
    coarse = np.linspace(-8, 8, 16001)
    fine = np.linspace(-10, 10, 40001)
    phi_coarse, phi_fine = normal_cdf(coarse), normal_cdf(fine)
    mc, gamma, grid_changes = [], [], []
    ranks = np.arange(1, REPETITIONS + 1)
    bound = (33 / 4) * (12 / np.e - 2) / np.sqrt(sizes)
    print(f'Exp(rate={RATE:g}); M={REPETITIONS:,} saved Section 2 scores per n')
    print('  n  Monte Carlo  Gamma grid  BE bound')
    for n, b in zip(sizes, bound):
        z = np.sort(scores[labels == n])
        assert len(z) == REPETITIONS
        phi = normal_cdf(z)
        mc.append(max(np.max(ranks / REPETITIONS - phi),
                      np.max(phi - (ranks - 1) / REPETITIONS)))
        gamma.append(gamma_distance(n, fine, phi_fine))
        grid_changes.append(abs(gamma[-1] - gamma_distance(n, coarse, phi_coarse)))
        print(f'{n:3}  {mc[-1]:.6f}     {gamma[-1]:.6f}    {b:.6f}')

    fig, ax = plt.subplots(figsize=(8, 5))
    for values, label, marker in [(mc, r'Monte Carlo ($M=10^5$)', 'o'),
                                  (gamma, 'Gamma (grid maximum)', 's')]:
        slope = np.polyfit(np.log(sizes), np.log(values), 1)[0]
        summary = f'slope {slope:.4f} (BE slope difference {slope + 0.5:+.4f})'
        ax.loglog(sizes, values, marker=marker, label=f'{label}: {summary}')
        print(f'{label}: {summary}')
    ratio = bound / gamma
    ax.loglog(sizes, bound, 'k--', label=f'Berry–Esseen: slope −0.5; {ratio.min():.1f}–{ratio.max():.1f}× Gamma')
    ax.set(title='Normal approximation for standardized exponential sums',
           xlabel='Sample size n', ylabel='Maximum absolute CDF difference')
    ax.legend()
    fig.tight_layout()
    path = Path('plots/section_3_1_normal_error.png')
    path.parent.mkdir(exist_ok=True)
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f'Maximum grid refinement change: {max(grid_changes):.3g}; saved {path}')


if __name__ == '__main__':
    main()
