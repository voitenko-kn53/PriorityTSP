def nearest_neighbor(problem):
    unvisited = set(range(1, problem.n))
    route = [0]
    current = 0

    while unvisited:
        nearest = min(unvisited, key=lambda city: problem.distance(current, city))

        route.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    route.append(0)

    return route, problem.objective(route)