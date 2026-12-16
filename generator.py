import numpy as np
from problem import Problem


def generate_problem(n, priority_ratio=0.2, weight=1.0, seed=42):
    rng = np.random.default_rng(seed)

    cities = rng.uniform(0, 100, size=(n + 1, 2))

    priority_count = int(n * priority_ratio)

    priority = rng.choice(np.arange(1, n + 1), size=priority_count, replace=False)

    return Problem(cities, priority, weight)