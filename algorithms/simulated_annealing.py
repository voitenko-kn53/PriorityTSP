import math
import random
from algorithms.nearest_neighbor import nearest_neighbor


def simulated_annealing(problem, initial_temp=200, final_temp=0.0001, cooling_rate=0.995, seed=42):
    rng = random.Random(seed)

    current_route, current_value = nearest_neighbor(problem)

    best_route = current_route.copy()
    best_value = current_value

    temperature = initial_temp

    while temperature > final_temp:
        i, j = sorted(rng.sample(range(1, len(current_route) - 1), 2))

        new_route = current_route[:i] + current_route[i:j + 1][::-1] + current_route[j + 1:]

        new_value = problem.objective(new_route)

        delta = new_value - current_value

        if delta <= 0 or rng.random() < math.exp(-delta / temperature):
            current_route = new_route
            current_value = new_value

            if current_value < best_value:
                best_route = current_route.copy()
                best_value = current_value

        temperature *= cooling_rate

    return best_route, best_value