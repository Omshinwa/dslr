import sys
import matplotlib.pyplot as plt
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
    courses = df.select_dtypes("number").columns.drop("Index")

    scores = {}
    for pair in itertools.combinations(courses, 2):
        scores[pair] = correlation(df, pair[0], pair[1])

    scores = sorted(scores.items(), key=lambda item: abs(item[1]), reverse=True)
    for pair, score in scores:
        print(f"{pair[0]:<30} vs {pair[1]:<30} {score:.3f}")

    for item in scores:
        plt.title(f"{item[0][0]} vs {item[0][0][1]}:")
        plt.scatter(x=df[item[0][0]], y=df[item[0][1]])
        plt.show()


def correlation(df: pd.DataFrame, a: str, b: str):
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
    scatter_plot()
