# From this visualization, which features are you going to use for your logistic regression?

# displays a pair plot or scatter plot matrix

import sys
import matplotlib.pyplot as plt
import pandas as pd
from logger import logger
from Stats import Stats
import itertools
import histogram as histo
import scatter_plot as scat

# What are the two features that are similar?
# seems like Astronomy, Herbology, Ancient Runes


def pair_plot(file: str = "datasets/dataset_train.csv"):
    """
    display some scatter plot
    """
    df = pd.read_csv(file)
    courses = df.select_dtypes("number").columns.drop("Index")

    max_course = min(len(courses), 50)
    fig, axes = plt.subplots(max_course, max_course)

    for row, y_course in enumerate(courses):
        if row >= max_course:
            break
        for col, x_course in enumerate(courses):
            if col >= max_course:
                break
            ax = axes[row, col]
            if row == col:
                histo.draw_course_ax(ax, x_course, df)
                ...  # histogram of x_course, one per house
            else:
                scat.draw_pair_ax(ax, x_course, y_course, df)
                ...  # scatter x_course vs y_course, one per house
            ax.set_xticks([])   # remove tick marks from the x and y axes
            ax.set_yticks([])
            if col == 0:
                ax.set_ylabel(y_course[:15], fontsize=7, rotation=90)
            if row == max_course - 1:
                ax.set_xlabel(x_course[:15], fontsize=7, rotation=0)
    plt.show()


if __name__ == "__main__":
    if len(sys.argv) > 2:
        logger.error("usage: python scatter_plot.py <dataset.csv>")
        sys.exit(1)
    try:
        pair_plot(*sys.argv[1:])
    except KeyboardInterrupt:
        print()  # stopping before the last graph is expected
    except KeyError as e:
        logger.error("missing column: %s", e)
        sys.exit(1)
    except Exception as e:
        logger.error("%s", e)
        sys.exit(1)
