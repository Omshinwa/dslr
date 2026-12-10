import sys
from logger import logger
from Stats import STATS, load_stats


def describe(file: str = "datasets/dataset_train.csv", number_of_column_to_display=0):

    columns = load_stats(file)

    # limit the number of rows
    if number_of_column_to_display > 0:
        while len(columns) > number_of_column_to_display:
            columns.popitem()  # removes the last-inserted key

    # each column is as wide as its longest cell (header or value), plus a gap
    widths = {}
    for name in columns:
        # get the name of the stat
        cells = [f"{getattr(columns[name], attr):.6f}" for attr in STATS.values()]
        widths[name] = max(min(15, len(name)), *(len(c) for c in cells)) + 2
        # we calc the biggest cell

    # header row: blank label slot, then the feature names
    print(" " * 8, end="")
    for name in columns:
        print(f"{name[:15]:>{widths[name]}}", end="")
    print()

    for label, attr in STATS.items():
        print(f"{label:<8}", end="")
        for name in columns:
            print(f"{getattr(columns[name], attr):>{widths[name]}.6f}", end="")
        print()  # just prints a newline


if __name__ == "__main__":
    if len(sys.argv) > 2:
        logger.error("usage: python describe.py <dataset.csv>")
        sys.exit(1)
    try:
        if len(sys.argv) == 1:
            describe("datasets/dataset_train.csv", 3)
        else:
            describe(sys.argv[1])
    except Exception as e:
        logger.error("%s", e)
        sys.exit(1)
