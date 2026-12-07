import pandas as pd
import math
from logger import logger
from pandas.api.types import is_numeric_dtype
from Stats import Stats


def describe(file: str):
    result: dict[str, Stats] = {}
    print(file)
    try:
        df = pd.read_csv(file)
    except (FileNotFoundError, pd.errors.EmptyDataError, pd.errors.ParserError) as e:
        logger.error("INVALID FILE: %s", e)
        return
    for name in df.columns:
        column = df[name]
        values = []
        for value in column:
            if not is_numeric_dtype(df[name]):
                continue
            if not math.isnan(value):
                values.append(value)
        if len(values):
            result[name] = Stats(values)

    STATS = {
        "Count": "count", "Mean": "mean", "Std": "std", "Min": "min",
        "25%": "q25", "50%": "q50", "75%": "q75", "Max": "max",
    }

    columns = list(result)[:5]

    # each column is as wide as its longest cell (header or value), plus a gap
    widths = {}
    for name in columns:
        cells = [f"{getattr(result[name], attr):.6f}" for attr in STATS.values()]
        widths[name] = max(len(name), *(len(c) for c in cells)) + 2

    # header row: blank label slot, then the feature names
    print(" " * 8, end="")
    for name in columns:
        print(f"{name:>{widths[name]}}", end="")
    print()

    for label, attr in STATS.items():
        print(f"{label:<8}", end="")
        for name in columns:
            print(f"{getattr(result[name], attr):>{widths[name]}.6f}", end="")
        print()


if __name__ == "__main__":
    describe("datasets/dataset_traineee.csv")
    describe("datasets/dataset_train.csv")
