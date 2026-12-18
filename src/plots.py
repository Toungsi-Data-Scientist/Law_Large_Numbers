import matplotlib.pyplot as plt

def die_histogram(x, path):
    fig, ax = plt.subplots()
    ax.hist(x, bins=range(1, 8), align="left", rwidth=0.8, edgecolor="black")
    ax.set_xticks(range(1, 7))
    ax.set_title(f"{len(x)} rolls of a die")
    ax.set_xlabel("Face")
    ax.set_ylabel("Frequency")
    fig.savefig(path, dpi=150)
    plt.close(fig)