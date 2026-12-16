from itertools import permutations


def brute_force(problem):
    best_route = None
    best_value = float("inf")

    for order in permutations(range(1, problem.n)):
        route = [0] + list(order) + [0]
        value = problem.objective(route)

        if value < best_value:
            best_value = value
            best_route = route

    return best_route, best_value