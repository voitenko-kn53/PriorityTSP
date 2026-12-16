import numpy as np


class Problem:
    def __init__(self, cities, priority, weight=1.0):
        self.cities = np.array(cities, dtype=float)
        self.priority = set(priority)
        self.weight = weight
        self.n = len(cities)

    def distance(self, i, j):
        return np.linalg.norm(self.cities[i] - self.cities[j])

    def route_length(self, route):
        length = 0

        for i in range(len(route) - 1):
            length += self.distance(route[i], route[i + 1])

        return length

    def priority_waiting(self, route):
        if not self.priority:
            return 0

        distance = 0
        waiting = 0

        for i in range(1, len(route)):
            distance += self.distance(route[i - 1], route[i])

            if route[i] in self.priority:
                waiting += distance

        return waiting / len(self.priority)

    def objective(self, route):
        length = self.route_length(route)
        waiting = self.priority_waiting(route)

        return length + self.weight * waiting