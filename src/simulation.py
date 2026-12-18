import numpy as np

def toss_coin(n, seed=1):
    """Head = 0, Tail = 1."""
    return np.random.default_rng(seed).integers(0, 2, size=n)

def roll_die(n, seed=1):
    return np.random.default_rng(seed).integers(1, 7, size=n)

def coin_summary(x):
    p_tail = x.mean()
    tails = int(round(p_tail * len(x)))
    return p_tail, len(x) - tails, tails