import sys
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
import pandas as pd
from logger import logger
from Stats import Stats, HOUSES
import itertools

# What are the two features that are similar?


def scatter_plot(file: str = "datasets/dataset_train.csv"):
    """
    display some scatter plot
    """
    df = pd.read_csv(file)
    # an empty "Hogwarts House" column (dataset_test.csv) is read as numeric
    courses = df.select_dtypes("number").columns.drop(["Index", "Hogwarts House"], errors="ignore")

    scores = {}
    for pair in itertools.combinations(courses, 2):
        scores[pair] = correlation(df, pair[0], pair[1])

    scores = sorted(scores.items(), key=lambda item: abs(item[1]), reverse=True)
    for pair, score in scores:
        print(f"{pair[0]:<30} vs {pair[1]:<30} {score:.3f}")

    for (a, b), score in scores:
        plt.title(f"{a} vs {b} (r = {score:.3f})")
        plt.xlabel(a)
        plt.ylabel(b)
        plt.scatter(x=df[a], y=df[b])
        plt.show()


def draw_pair_ax(ax: Axes, x: str, y: str, df: pd.DataFrame):
    """
    Draws course a (x) vs course b (y), one color per house
    used in pair_plot.py
    x: course used for the x
    y: course used for the y
    """
    COLORS = ["red", "gold", "blue", "green"]

    for house, color in zip(HOUSES, COLORS):
        students = df[df["Hogwarts House"] == house]
        # small dots: the cells of a pair plot are tiny
        ax.scatter(x=students[x], y=students[y], s=1, alpha=0.5, color=color, label=house)


def correlation(df: pd.DataFrame, a: str, b: str):
    # TODO review the Pearson correlation?
    """
    Pearson correlation
    a: course A
    b: course B
    """
    # keep only students who have both scores, so the pairs stay aligned
    both = df[[a, b]].dropna()
    x, y = Stats(list(both[a])), Stats(list(both[b]))
    cov = sum((i - x.mean) * (j - y.mean) for i, j in zip(x.values, y.values))
    return cov / ((x.count - 1) * x.std * y.std)


if __name__ == "__main__":
    if len(sys.argv) > 2:
        logger.error("usage: python scatter_plot.py <dataset.csv>")
        sys.exit(1)
    try:
        scatter_plot(*sys.argv[1:])
    except KeyboardInterrupt:
        print()  # stopping before the last graph is expected
    except KeyError as e:
        logger.error("missing column: %s", e)
        sys.exit(1)
    except Exception as e:
        logger.error("%s", e)
        sys.exit(1)
