"""
This file has some common functions such as loading the data
into a class Stats
"""

from logger import logger
from pandas.api.types import is_numeric_dtype
import pandas as pd
import math

HOUSES = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]
COURSES = [
    "Arithmancy",
    "Astronomy",
    "Herbology",
    "Defense Against the Dark Arts",
    "Divination",
    "Muggle Studies",
    "Ancient Runes",
    "History of Magic",
    "Transfiguration",
    "Potions",
    "Care of Magical Creatures",
    "Charms",
    "Flying",
]

STATS = {
    "Count": "count", "Mean": "mean", "Std": "std", "Min": "min",
    "25%": "q25", "50%": "q50", "75%": "q75", "Max": "max",
}


def load_stats(file: str) -> dict[str, Stats]:
    """
    load the csv into a column -> Stat
    """
    result: dict[str, Stats] = {}
    df = pd.read_csv(file)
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
        raise Exception(f"NO NUMERICAL FEATURES in {file}")
    return result


class Stats:
    """
    Gives the stats on a list of numbers
    """

    def __init__(self, values: list[float]):
        values = [v for v in values if not math.isnan(v)]
        self.values = values
        self.count = len(values)
        self.mean = sum(values) / self.count
        self.std = self.ft_std(self.mean, values)
        sorted_values = sorted(values)
        self.q25 = self.ft_percentile(sorted_values, 0.25)
        self.q50 = self.ft_percentile(sorted_values, 0.50)
        self.q75 = self.ft_percentile(sorted_values, 0.75)
        self.min = sorted_values[0]
        self.max = sorted_values[-1]

    @staticmethod
    def ft_std(mean: float, values: list[float]) -> float:
        devs: list[float] = []
        for n in values:
            devs.append((n - mean)**2)
        if len(values) <= 1:
            return float("nan")
        variance = sum(devs) / (len(values) - 1)
        return variance**0.5

    @staticmethod
    def ft_percentile(sorted_values: list[float], p: float) -> float:
        pos = (len(sorted_values) - 1) * p
        low = int(pos)          # whole part (rounds down for positive numbers)
        frac = pos - low        # decimal part
        if frac == 0:
            return sorted_values[low]
        return sorted_values[low] + frac * (sorted_values[low + 1] - sorted_values[low])
