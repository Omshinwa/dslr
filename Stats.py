class Stats:
    def __init__(self, values: list[float]):
        self.count = len(values)
        self.mean = sum(values) / self.count
        self.std = self.ft_std(self.mean, values)
        self.q25 = self.ft_percentile(values, 0.25)
        self.q50 = self.ft_percentile(values, 0.50)
        self.q75 = self.ft_percentile(values, 0.75)
        self.max = max(values)
        self.min = min(values)

    @staticmethod
    def ft_std(mean: float, values: list[float]) -> float:
        devs: list[float] = []
        for n in values:
            devs.append((n - mean)**2)
        variance = sum(devs) / len(values)
        return variance**0.5

    @staticmethod
    def ft_percentile(values: list[float], ratio: float) -> float:
        return 0.2
