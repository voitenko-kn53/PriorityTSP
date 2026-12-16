import matplotlib.pyplot as plt

from generator import generate_problem
from visualization import plot_cities, plot_route, plot_portfolio

from experiments import (
    compare_algorithms,
    experiment_temperature,
    experiment_final_temperature,
    experiment_cooling_rate,
    experiment_problem_size,
    experiment_weight,
    experiment_priority_ratio
)


def print_results(results, key, label, multiplier=1):
    print("=" * 85)
    print(f"{label:<20}{'Довжина':>15}{'Очікування':>15}{'Цільова функція':>20}{'Час, с':>15}")
    print("=" * 85)

    for r in results:
        value = r[key]

        if isinstance(value, (int, float)):
            value = f"{value * multiplier:g}"

        print(f"{value:<20}{r['length']:>15.4f}{r['waiting']:>15.4f}{r['objective']:>20.4f}{r['time']:>15.6f}")

    print("=" * 85)


def plot_results(x, y, xlabel, ylabel, title, color, logarithmic=False, categorical=False):
    plt.figure(figsize=(9, 6))

    if categorical:
        positions = list(range(len(x)))
        plt.plot(positions, y, marker="o", color=color)
        plt.xticks(positions, [str(value) for value in x])
    else:
        plt.plot(x, y, marker="o", color=color)

        if logarithmic:
            plt.xscale("log")
        else:
            plt.xticks(x)

    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


def run_comparison():
    n = 50
    priority_ratio = 0.25
    weight = 1.0
    seed = 42

    problem = generate_problem(n=n, priority_ratio=priority_ratio, weight=weight, seed=seed)

    print("\nПорівняння алгоритмів")
    print(f"Кількість клієнтів: {n}")
    print(f"Частка пріоритетних клієнтів: {priority_ratio}")
    print(f"Ваговий коефіцієнт: {weight}")
    print(f"Seed: {seed}")
    print(f"Пріоритетні клієнти: {sorted(problem.priority)}")

    results = compare_algorithms(n=n, priority_ratio=priority_ratio, weight=weight, seed=seed)
    plot_portfolio(problem, results)

    print_results(results, "algorithm", "Алгоритм")

    for r in results:
        print(f"\n{r['algorithm']}")
        print(f"Маршрут: {r['route']}")

    plot_cities(problem)

    for r in results:
        title = f"{r['algorithm']}: F = {r['objective']:.4f}"
        plot_route(problem, list(r["route"]), title)


def run_initial_temperature():
    print("\nДослідження початкової температури")

    results = experiment_temperature()

    print_results(results, "temperature", "Температура")

    temperatures = [r["temperature"] for r in results]
    objectives = [r["objective"] for r in results]
    times = [r["time"] for r in results]

    plot_results(temperatures, objectives, "Початкова температура", "Середнє значення цільової функції", "Вплив початкової температури на якість розв'язку", "royalblue", logarithmic=True)

    plot_results(temperatures, times, "Початкова температура", "Середній час виконання, с", "Вплив початкової температури на час виконання", "darkorange", logarithmic=True)


def run_final_temperature():
    print("\nДослідження кінцевої температури")

    results = experiment_final_temperature()

    print_results(results, "temperature", "Температура")

    temperatures = [r["temperature"] for r in results]
    objectives = [r["objective"] for r in results]
    times = [r["time"] for r in results]

    plot_results(temperatures, objectives, "Кінцева температура", "Середнє значення цільової функції", "Вплив кінцевої температури на якість розв'язку", "royalblue", logarithmic=True)

    plot_results(temperatures, times, "Кінцева температура", "Середній час виконання, с", "Вплив кінцевої температури на час виконання", "darkorange", logarithmic=True)


def run_cooling_rate():
    print("\nДослідження коефіцієнта охолодження")

    results = experiment_cooling_rate()

    print_results(results, "cooling_rate", "Коефіцієнт")

    rates = [r["cooling_rate"] for r in results]
    objectives = [r["objective"] for r in results]
    times = [r["time"] for r in results]

    plot_results(rates, objectives, "Коефіцієнт охолодження", "Середнє значення цільової функції", "Вплив коефіцієнта охолодження на якість розв'язку", "royalblue", categorical=True)

    plot_results(rates, times, "Коефіцієнт охолодження", "Середній час виконання, с", "Вплив коефіцієнта охолодження на час виконання", "darkorange", categorical=True)


def plot_problem_size(results, metric, ylabel, title, logarithmic=False):
    colors = {
        "Brute Force": "crimson",
        "Nearest Neighbor": "royalblue",
        "2-opt": "seagreen",
        "Simulated Annealing": "darkorange"
    }

    plt.figure(figsize=(10, 6))

    for name, color in colors.items():
        values = [r for r in results if r["algorithm"] == name]

        sizes = [r["n"] for r in values]
        measurements = [r[metric] for r in values]

        plt.plot(sizes, measurements, marker="o", label=name, color=color)

    if logarithmic:
        plt.yscale("log")

    plt.xticks(sorted(set(r["n"] for r in results)))
    plt.xlabel("Кількість клієнтів")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.show()


def run_problem_size():
    results = experiment_problem_size()

    print("\nДослідження впливу кількості клієнтів")
    print("=" * 100)

    print(f"{'N':<6}{'Алгоритм':<25}{'Довжина':>15}{'Очікування':>15}{'Цільова функція':>20}{'Час, с':>15}")

    print("=" * 100)

    for r in results:
        print(f"{r['n']:<6}{r['algorithm']:<25}{r['length']:>15.4f}{r['waiting']:>15.4f}{r['objective']:>20.4f}{r['time']:>15.6f}")

    print("=" * 100)

    plot_problem_size(results, "length", "Середня довжина маршруту", "Залежність довжини маршруту від кількості клієнтів")

    plot_problem_size(results, "objective", "Середнє значення цільової функції", "Залежність цільової функції від кількості клієнтів")

    plot_problem_size(results, "time", "Середній час виконання, с", "Залежність часу виконання від кількості клієнтів", logarithmic=True)


def run_weight():
    print("\nДослідження впливу вагового коефіцієнта")

    results = experiment_weight()

    print_results(results, "weight", "Вага")

    weights = [r["weight"] for r in results]
    lengths = [r["length"] for r in results]
    waiting = [r["waiting"] for r in results]

    plot_results(weights, lengths, "Ваговий коефіцієнт", "Середня довжина маршруту", "Вплив вагового коефіцієнта на довжину маршруту", "royalblue")

    plot_results(weights, waiting, "Ваговий коефіцієнт", "Середня накопичена відстань", "Вплив вагового коефіцієнта на очікування пріоритетних клієнтів", "darkorange")


def run_priority_ratio():
    print("\nДослідження впливу частки пріоритетних клієнтів")

    results = experiment_priority_ratio()

    print_results(results, "ratio", "Частка, %", multiplier=100)

    percentages = [r["ratio"] * 100 for r in results]
    lengths = [r["length"] for r in results]
    waiting = [r["waiting"] for r in results]

    plot_results(percentages, lengths, "Частка пріоритетних клієнтів, %", "Середня довжина маршруту", "Вплив частки пріоритетних клієнтів на довжину маршруту", "royalblue")

    plot_results(percentages, waiting, "Частка пріоритетних клієнтів, %", "Середня накопичена відстань", "Вплив частки пріоритетних клієнтів на очікування", "darkorange")

def main():
    actions = {
        "1": run_comparison,
        "2": run_initial_temperature,
        "3": run_final_temperature,
        "4": run_cooling_rate,
        "5": run_problem_size,
        "6": run_weight,
        "7": run_priority_ratio
    }

    while True:
        print("\n" + "=" * 65)
        print("ЗАДАЧА КОМІВОЯЖЕРА З ПРІОРИТЕТНИМИ КЛІЄНТАМИ")
        print("=" * 65)

        print("1. Порівняння алгоритмів")
        print("2. Дослідження початкової температури")
        print("3. Дослідження кінцевої температури")
        print("4. Дослідження коефіцієнта охолодження")
        print("5. Дослідження кількості клієнтів")
        print("6. Дослідження вагового коефіцієнта")
        print("7. Дослідження частки пріоритетних клієнтів")
        print("0. Завершення роботи")

        choice = input("\nОберіть пункт меню: ")

        if choice == "0":
            print("Роботу програми завершено")
            break

        if choice in actions:
            actions[choice]()
        else:
            print("Некоректний пункт меню")


if __name__ == "__main__":
    main()