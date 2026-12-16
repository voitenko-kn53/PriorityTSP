from algorithms.nearest_neighbor import nearest_neighbor


def two_opt(problem):
    best_route, best_value = nearest_neighbor(problem)

    improved = True

    while improved:
        improved = False

        for i in range(1, len(best_route) - 2):
            for j in range(i + 1, len(best_route) - 1):

                new_route = best_route[:i] + best_route[i:j + 1][::-1] + best_route[j + 1:]

                new_value = problem.objective(new_route)

                if new_value < best_value - 1e-9:
                    best_route = new_route
                    best_value = new_value
                    improved = True

    return best_route, best_value