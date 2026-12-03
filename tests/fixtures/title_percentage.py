import matplotlib.pyplot as plt

for label_change in (False, True):
    fig, ax = plt.subplots()
    ax.bar(["Before", "After"], [80, 100])
    ax.set_ylim(0, 120)
    ax.set_yticks([])
    ax.spines[["left", "right", "top"]].set_visible(False)
    ax.set_ylabel("Orders")
    fig.suptitle("Orders rose 25% in 2024")
    ax.bar_label(ax.containers[0])
    if label_change:
        ax.annotate(
            "+25.0% vs. before",
            (1, 100),
            xytext=(0, 15),
            textcoords="offset points",
            ha="center",
        )
