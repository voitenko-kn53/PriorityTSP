from time import perf_counter
from statistics import mean

from generator import generate_problem
from algorithms.brute_force import brute_force
from algorithms.nearest_neighbor import nearest_neighbor
from algorithms.two_opt import two_opt
from algorithms.simulated_annealing import simulated_annealing


def measure_algorithm(problem, name, algorithm):
    start = perf_counter()
    route, value = algorithm(problem)
    elapsed = perf_counter() - start

    return {
        "algorithm": name,
        "route": route,
        "length": problem.route_length(route),
        "waiting": problem.priority_waiting(route),
        "objective": value,
        "time": elapsed
    }


def compare_algorithms(n, priority_ratio=0.25, weight=1.0, seed=42):
    problem = generate_problem(n=n, priority_ratio=priority_ratio, weight=weight, seed=seed)

    algorithms = {}

    if n <= 8:
        algorithms["Brute Force"] = brute_force

    algorithms["Nearest Neighbor"] = nearest_neighbor
    algorithms["2-opt"] = two_opt
    algorithms["Simulated Annealing"] = simulated_annealing

    results = []

    for name, algorithm in algorithms.items():
        result = measure_algorithm(problem, name, algorithm)
        results.append(result)

    return results


def experiment_temperature():
    temperatures = [10, 50, 100, 200, 1000, 10000]
    seeds = [42, 43, 44, 45, 46]

    results = []

    for temperature in temperatures:
        measurements = []

        for seed in seeds:
            problem = generate_problem(n=50, priority_ratio=0.25, weight=1.0, seed=seed)

            algorithm = lambda p: simulated_annealing(p, initial_temp=temperature, final_temp=0.0001, cooling_rate=0.995, seed=seed)

            result = measure_algorithm(problem, "Simulated Annealing", algorithm)
            measurements.append(result)

        results.append({
            "temperature": temperature,
            "length": mean(r["length"] for r in measurements),
            "waiting": mean(r["waiting"] for r in measurements),
            "objective": mean(r["objective"] for r in measurements),
            "time": mean(r["time"] for r in measurements)
        })

    return results


def experiment_final_temperature():
    temperatures = [1, 0.1, 0.01, 0.001, 0.0001]
    seeds = [42, 43, 44, 45, 46]

    results = []

    for temperature in temperatures:
        measurements = []

        for seed in seeds:
            problem = generate_problem(n=50, priority_ratio=0.25, weight=1.0, seed=seed)

            algorithm = lambda p: simulated_annealing(p, initial_temp=10, final_temp=temperature, cooling_rate=0.995, seed=seed)

            result = measure_algorithm(problem, "Simulated Annealing", algorithm)
            measurements.append(result)

        results.append({
            "temperature": temperature,
            "length": mean(r["length"] for r in measurements),
            "waiting": mean(r["waiting"] for r in measurements),
            "objective": mean(r["objective"] for r in measurements),
            "time": mean(r["time"] for r in measurements)
        })

    return results


def experiment_cooling_rate():
    cooling_rates = [0.9, 0.95, 0.99, 0.995, 0.999]
    seeds = [42, 43, 44, 45, 46]

    results = []

    for rate in cooling_rates:
        measurements = []

        for seed in seeds:
            problem = generate_problem(n=50, priority_ratio=0.25, weight=1.0, seed=seed)

            algorithm = lambda p: simulated_annealing(p, initial_temp=10, final_temp=0.0001, cooling_rate=rate, seed=seed)

            result = measure_algorithm(problem, "Simulated Annealing", algorithm)
            measurements.append(result)

        results.append({
            "cooling_rate": rate,
            "length": mean(r["length"] for r in measurements),
            "waiting": mean(r["waiting"] for r in measurements),
            "objective": mean(r["objective"] for r in measurements),
            "time": mean(r["time"] for r in measurements)
        })

    return results


def experiment_problem_size():
    sizes = [8, 20, 50, 100, 200]
    seeds = [42, 43, 44, 45, 46]

    results = []

    for n in sizes:
        measurements = {}

        print(f"Виконується дослідження для N = {n}...", flush=True)

        for seed in seeds:
            problem = generate_problem(n=n, priority_ratio=0.25, weight=1.0, seed=seed)

            algorithms = {}

            if n <= 8:
                algorithms["Brute Force"] = brute_force

            algorithms["Nearest Neighbor"] = nearest_neighbor
            algorithms["2-opt"] = two_opt
            algorithms["Simulated Annealing"] = lambda p: simulated_annealing(p, initial_temp=10, final_temp=0.0001, cooling_rate=0.995, seed=seed)

            for name, algorithm in algorithms.items():
                result = measure_algorithm(problem, name, algorithm)

                if name not in measurements:
                    measurements[name] = []

                measurements[name].append(result)

        for name, values in measurements.items():
            results.append({
                "n": n,
                "algorithm": name,
                "length": mean(r["length"] for r in values),
                "waiting": mean(r["waiting"] for r in values),
                "objective": mean(r["objective"] for r in values),
                "time": mean(r["time"] for r in values)
            })

    return results


def experiment_weight():
    weights = [0, 0.5, 1, 2, 5, 10]
    seeds = [42, 43, 44, 45, 46]

    results = []

    for weight in weights:
        measurements = []

        for seed in seeds:
            problem = generate_problem(n=50, priority_ratio=0.25, weight=weight, seed=seed)

            algorithm = lambda p: simulated_annealing(p, initial_temp=10, final_temp=0.0001, cooling_rate=0.995, seed=seed)

            result = measure_algorithm(problem, "Simulated Annealing", algorithm)
            measurements.append(result)

        results.append({
            "weight": weight,
            "length": mean(r["length"] for r in measurements),
            "waiting": mean(r["waiting"] for r in measurements),
            "objective": mean(r["objective"] for r in measurements),
            "time": mean(r["time"] for r in measurements)
        })

    return results


def experiment_priority_ratio():
    ratios = [0.1, 0.25, 0.5, 0.75, 1.0]
    seeds = [42, 43, 44, 45, 46]

    results = []

    for ratio in ratios:
        measurements = []

        for seed in seeds:
            problem = generate_problem(n=50, priority_ratio=ratio, weight=1.0, seed=seed)

            algorithm = lambda p: simulated_annealing(p, initial_temp=10, final_temp=0.0001, cooling_rate=0.995, seed=seed)

            result = measure_algorithm(problem, "Simulated Annealing", algorithm)
            measurements.append(result)

        results.append({
            "ratio": ratio,
            "length": mean(r["length"] for r in measurements),
            "waiting": mean(r["waiting"] for r in measurements),
            "objective": mean(r["objective"] for r in measurements),
            "time": mean(r["time"] for r in measurements)
        })

    return results