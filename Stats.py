class Stats:
    def __init__(self, values: list[float]):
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
