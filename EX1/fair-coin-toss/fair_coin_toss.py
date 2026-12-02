"""Generate one sample and plot the exact distribution of the fraction of tails."""
from math import comb
from pathlib import Path
from random import Random

import matplotlib

matplotlib.use("Agg")  # Save the plot without opening a window.
import matplotlib.pyplot as plt


if __name__ == "__main__":
    n = 20
    rng = Random(42)
    tosses = [rng.randrange(2) for _ in range(n)]
    print(f"Tosses (0=heads, 1=tails): {tosses}")
    print(f"Sample mean: {sum(tosses) / n:.2f}")

    # Each of the 2**n ordered sequences has the same probability.
    means = [k / n for k in range(n + 1)]
    probabilities = [comb(n, k) / 2**n for k in range(n + 1)]
    fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
    ax.bar(means, probabilities, width=0.85 / n, color="#286b91")
    ax.set(title=f"Average of {n} fair coin tosses", xlabel="Sample mean (fraction of tails)",
           ylabel="Probability")
    ax.set_xticks(means[::2])
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.25)
    fig.savefig(Path(__file__).with_name("histogram.png"), dpi=160)
    plt.close(fig)
