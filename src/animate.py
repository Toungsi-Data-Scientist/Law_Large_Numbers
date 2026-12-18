import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

def _frames(n, k=120):
    return np.unique(np.linspace(1, n, k, dtype=int))

def animate_coin(x, path):
    n = len(x)
    run = np.cumsum(x) / np.arange(1, n + 1)
    fig, ax = plt.subplots()
    ax.set_xlim(0, n)
    ax.set_ylim(0, 1)
    ax.axhline(0.5, color="red", ls="--", label="True 0.5")
    ax.set_xlabel("Tosses")
    ax.set_ylabel("Proportion of tails")
    ax.legend()
    (line,) = ax.plot([], [])
    def update(k):
        line.set_data(np.arange(1, k + 1), run[:k])
        ax.set_title(f"{k} tosses: tails = {run[k-1]:.3f}")
        return (line,)
    ani = FuncAnimation(fig, update, frames=_frames(n))
    ani.save(path, writer=PillowWriter(fps=15))
    plt.close(fig)

def animate_die(x, path):
    n = len(x)
    fig, ax = plt.subplots()
    bars = ax.bar(range(1, 7), [0] * 6, edgecolor="black")
    ax.set_xlabel("Face")
    ax.set_ylabel("Frequency")
    def update(k):
        counts = np.bincount(x[:k], minlength=7)[1:]
        for b, c in zip(bars, counts):
            b.set_height(c)
        ax.set_ylim(0, max(counts.max() * 1.15, 1))
        ax.set_title(f"{k} rolls")
        return bars
    ani = FuncAnimation(fig, update, frames=_frames(n))
    ani.save(path, writer=PillowWriter(fps=15))
    plt.close(fig)