"""Section 2.1. Run with: uv run python run_cdf_overlay.py"""
from math import erfc, sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from run_multiple_repeats import RATE, REPETITIONS, SAMPLE_SIZES


def main():
    sizes, scores = np.loadtxt("data/section_2_sample_means.csv", delimiter=",",
                               skiprows=1, usecols=(0, 3), unpack=True)
    grid = np.linspace(-4, 6, 2501)
    fig, ax = plt.subplots(figsize=(8, 5))
    for n in SAMPLE_SIZES:
        z = np.sort(scores[sizes == n])
        assert len(z) == REPETITIONS
        # Count all saved scores <= each grid point (no histogram bins).
        cdf = np.searchsorted(z, grid, side="right") / len(z)
        ax.plot(grid, cdf, linewidth=1.2, label=f"n={n}")
        print(f"n={n:3d}, M={len(z):,}, empirical CDF at zero={np.mean(z <= 0):.5f}")
    phi = [0.5 * erfc(-x / sqrt(2)) for x in grid]
    ax.plot(grid, phi, "k--", label=r"Standard normal $\Phi(z)$")
    ax.set(title=f"Standardized Exp(rate={RATE:g}) means: {REPETITIONS:,} repetitions per n",
           xlabel="Standardized sample mean (z)", ylabel="Cumulative probability",
           xlim=(grid[0], grid[-1]), ylim=(-0.01, 1.01))
    ax.legend(loc="center left", bbox_to_anchor=(1, 0.5))
    fig.tight_layout()
    path = Path("plots/section_2_1_cdf_overlay.png")
    path.parent.mkdir(exist_ok=True)
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
