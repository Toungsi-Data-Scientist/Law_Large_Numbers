import os
from src.simulation import toss_coin, roll_die, coin_summary
from src.plots import die_histogram
from src.animate import animate_coin, animate_die

os.makedirs("outputs", exist_ok=True)

# TA4.1 - coin
for n in (50, 600, 4000):
    x = toss_coin(n)
    p, heads, tails = coin_summary(x)
    print(f"{n} tosses: proportion of tails = {p:.3f}, heads = {heads}, tails = {tails}")
    animate_coin(x, f"outputs/coin_{n}.gif")

# TA4.2 - die
for n in (200, 1000, 6000):
    x = roll_die(n)
    die_histogram(x, f"outputs/die_{n}.png")
    animate_die(x, f"outputs/die_{n}.gif")