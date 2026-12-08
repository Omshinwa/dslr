import pandas as pd
import math
import sys
from logger import logger
from pandas.api.types import is_numeric_dtype
from Stats import Stats


def describe(file: str, number_of_column_to_display=0):
    result: dict[str, Stats] = {}
    try:
        df = pd.read_csv(file)
    except (OSError, UnicodeDecodeError, pd.errors.EmptyDataError, pd.errors.ParserError) as e:
        logger.error("INVALID FILE: %s", e)
        return
    for name in df.columns:
        if name == 'Index':  # ignore the index
            continue
        column = df[name]
        if not is_numeric_dtype(column):  # skip text columns
            continue
        values = []
        for value in column:
            if not math.isnan(value):
                values.append(value)
        if len(values):
            result[name] = Stats(values)
    if not result:
        logger.error("NO NUMERICAL FEATURES in %s", file)
        return

    STATS = {
        "Count": "count", "Mean": "mean", "Std": "std", "Min": "min",
        "25%": "q25", "50%": "q50", "75%": "q75", "Max": "max",
    }

    # limit the number of rows?
    if number_of_column_to_display > 0:
        columns = list(result)[:number_of_column_to_display]
    else:
        columns = result

    # each column is as wide as its longest cell (header or value), plus a gap
    widths = {}
    for name in columns:
        cells = [f"{getattr(result[name], attr):.6f}" for attr in STATS.values()]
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
            print(f"{getattr(result[name], attr):>{widths[name]}.6f}", end="")
        print()  # just prints a newline


if __name__ == "__main__":
    if len(sys.argv) != 2:
        logger.error("usage: python describe.py <dataset.csv>")
        sys.exit(1)
    describe(sys.argv[1])
