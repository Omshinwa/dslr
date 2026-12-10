import sys
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
import pandas as pd
from logger import logger
from Stats import Stats, HOUSES

# Which Hogwarts course has a homogeneous score distribution between all four houses?


def draw_course(course: str, df: pd.DataFrame | None = None):
    """
    Draws the spread of score for a single course (by houses)
    """
    course_score = {}
    if df is None:
        df = pd.read_csv("datasets/dataset_train.csv")
        df = df.drop(columns="Index")
    for house in HOUSES:
        course_score[house] = df[df["Hogwarts House"] == house]

    COLORS = ["red", "gold", "blue", "green"]

    # define the same range for every house, so the bins line up
    stats = [Stats(course_score[house][course]) for house in HOUSES]
    low = min(s.min for s in stats)
    high = max(s.max for s in stats)

    for house, color in zip(HOUSES, COLORS):
        plt.hist(
            course_score[house][course],
            bins=30,
            range=(low, high),
            alpha=0.5,
            color=color,
            label=house,
            # there's more Hufflepuff, so we compare the densities
            # not raw quantities
            density=True,
        )

    plt.title(course)
    plt.xlabel("Score")
    plt.ylabel("Density")
    plt.legend(title="House")  # draw the labels
    plt.show()


def draw_course_ax(ax: Axes, course: str, df: pd.DataFrame):
    """
    Same as draw_course(), but draws on the given ax (one cell of a grid)
    used in pair_plot.py
    """
    COLORS = ["red", "gold", "blue", "green"]

    scores = [df[df["Hogwarts House"] == house][course] for house in HOUSES]

    # define the same range for every house, so the bins line up
    stats = [Stats(list(score)) for score in scores]
    low = min(s.min for s in stats)
    high = max(s.max for s in stats)

    for house, color, score in zip(HOUSES, COLORS, scores):
        ax.hist(
            score,
            bins=30,
            range=(low, high),
            alpha=0.5,
            color=color,
            label=house,
            density=True,
        )


def histogram(file: str = "datasets/dataset_train.csv"):
    """
    display some histogram
    """

    # before displaying the histogram, we will
    # score each course by how homogenous it is or not

    df = pd.read_csv(file)

    # get the names of the courses
    # basically a list containing the names of all columns with numbers only
    courses = df.select_dtypes("number").columns.drop("Index")

    scores = {}
    for course in courses:
        stats_per_house = []
        for house in HOUSES:
            single_column = list(df[df["Hogwarts House"] == house][course])
            stats_per_house.append(Stats(single_column))
        overall_std = Stats(list(df[course])).std
        mean_gap = Stats([s.mean for s in stats_per_house]).std / overall_std
        std_gap = Stats([s.std for s in stats_per_house]).std / overall_std
        scores[course] = mean_gap + std_gap

    # smallest score = most homogeneous
    sorted_courses = sorted(scores.items(), key=lambda item: item[1])
    for course, score in sorted_courses:
        print(f"{course:<30}{score:.3f}")

    for course, score in sorted_courses:
        draw_course(course, df)
        # press Q to show the next course


if __name__ == "__main__":
    if len(sys.argv) > 2:
        logger.error("usage: python histogram.py <dataset.csv>")
        sys.exit(1)
    try:
        if len(sys.argv) == 1:
            histogram()
        else:
            histogram(sys.argv[1])
    except KeyboardInterrupt:
        print()  # stopping before the last graph is expected
    except KeyError as e:
        logger.error("missing column: %s", e)
        sys.exit(1)
    except ZeroDivisionError:
        # Stats got an empty list, ex: dataset_test.csv has no houses
        logger.error("every house needs at least one score in every course")
        sys.exit(1)
    except Exception as e:
        logger.error("%s", e)
        sys.exit(1)
