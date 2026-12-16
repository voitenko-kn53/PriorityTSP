import matplotlib.pyplot as plt


def plot_cities(problem):
    cities = problem.cities

    regular = [i for i in range(1, problem.n) if i not in problem.priority]
    priority = sorted(problem.priority)

    plt.figure(figsize=(9, 8))

    plt.scatter(cities[regular, 0], cities[regular, 1], color="royalblue", label="Звичайні клієнти")
    plt.scatter(cities[priority, 0], cities[priority, 1], color="orange", label="Пріоритетні клієнти")
    plt.scatter(cities[0, 0], cities[0, 1], color="red", marker="s", s=100, label="Депо")

    plt.title("Карта точок доставки")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.axis("equal")
    plt.tight_layout()
    plt.show()


def plot_route(problem, route, title):
    cities = problem.cities

    regular = [i for i in range(1, problem.n) if i not in problem.priority]
    priority = sorted(problem.priority)

    plt.figure(figsize=(9, 8))

    plt.plot(cities[route, 0], cities[route, 1], color="gray", linewidth=1.5, label="Маршрут")

    plt.scatter(cities[regular, 0], cities[regular, 1], color="royalblue", label="Звичайні клієнти")
    plt.scatter(cities[priority, 0], cities[priority, 1], color="orange", label="Пріоритетні клієнти")
    plt.scatter(cities[0, 0], cities[0, 1], color="red", marker="s", s=100, label="Депо")

    for i in range(problem.n):
        plt.annotate(str(i), (cities[i, 0], cities[i, 1]), xytext=(6, 6), textcoords="offset points")

    for i in range(len(route) - 1):
        start = cities[route[i]]
        end = cities[route[i + 1]]
        middle = (start + end) / 2
        direction = (end - start) * 0.12

        plt.annotate("", xy=middle + direction, xytext=middle - direction, arrowprops=dict(arrowstyle="->", color="gray"))

    plt.title(title)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.axis("equal")
    plt.tight_layout()
    plt.show()

def plot_portfolio(problem, results):
    before = next(r for r in results if r["algorithm"] == "Nearest Neighbor")
    after = next(r for r in results if r["algorithm"] == "2-opt")

    cities = problem.cities
    regular = [i for i in range(1, problem.n) if i not in problem.priority]
    priority = sorted(problem.priority)

    # Обчислюю відсотки покращення
    length_gain = (before["length"] - after["length"]) / before["length"] * 100
    waiting_gain = (before["waiting"] - after["waiting"]) / before["waiting"] * 100
    objective_gain = (before["objective"] - after["objective"]) / before["objective"] * 100

    # Створюю обкладинку
    fig = plt.figure(figsize=(16, 12), dpi=100, facecolor="#f4f7fb")

    fig.text(0.5, 0.94, "ОПТИМІЗАЦІЯ МАРШРУТІВ ДОСТАВКИ", ha="center", va="center", fontsize=26, fontweight="bold", color="#14213d")

    fig.text(0.5, 0.885, f"Python  |  {problem.n - 1} клієнтів  |  Пріоритетна доставка", ha="center", va="center", fontsize=17, color="#475569")

    # Задаю окремі області для графіків
    axes = [
        fig.add_axes([0.06, 0.33, 0.42, 0.44]),
        fig.add_axes([0.52, 0.33, 0.42, 0.44])
    ]

    for ax, result, color in zip(axes, [before, after], ["#64748b", "#16a34a"]):
        route = list(result["route"])

        ax.plot(cities[route, 0], cities[route, 1], color=color, linewidth=2, alpha=0.85)

        ax.scatter(cities[regular, 0], cities[regular, 1], color="#2563eb", s=45, zorder=3)
        ax.scatter(cities[priority, 0], cities[priority, 1], color="#f59e0b", s=65, zorder=4)
        ax.scatter(cities[0, 0], cities[0, 1], color="#dc2626", marker="s", s=100, zorder=5)

        ax.set_xlim(-5, 105)
        ax.set_ylim(-5, 105)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])

        for spine in ax.spines.values():
            spine.set_color("#cbd5e1")

    # Підписую графіки
    fig.text(0.27, 0.81, "Nearest Neighbor", ha="center", fontsize=19, fontweight="bold")
    fig.text(0.73, 0.81, "2-opt", ha="center", fontsize=19, fontweight="bold")

    fig.text(0.27, 0.29, f"Довжина: {before['length']:.2f}", ha="center", fontsize=18)
    fig.text(0.73, 0.29, f"Довжина: {after['length']:.2f}", ha="center", fontsize=18)

    # Виводжу показники ефективності
    metrics = [
        (0.18, length_gain, "Довжина маршруту"),
        (0.50, waiting_gain, "Очікування"),
        (0.82, objective_gain, "Цільова функція")
    ]

    for x, gain, label in metrics:
        fig.text(x, 0.19, f"−{gain:.2f}%", ha="center", va="center", fontsize=32, fontweight="bold", color="#15803d")
        fig.text(x, 0.13, label, ha="center", va="center", fontsize=16, color="#14213d")

    fig.text(0.5, 0.045, "Сині — звичайні клієнти  |  Помаранчеві — пріоритетні  |  Червоний — депо", ha="center", fontsize=12, color="#475569")

    fig.savefig("portfolio.png", dpi=100)
    plt.show()