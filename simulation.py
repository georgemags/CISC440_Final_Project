from game import GameState
import constants as const
import random
import statistics
import csv


def run_game(seed, strategy):

    random.seed(seed)

    game = GameState(seed=seed)

    while not game.game_over():

        allocation = strategy(game)

        allocation = strategy(game)

        success = game.advanceRound(allocation)

        if not success:
            raise RuntimeError(
                f"Round {game.round} failed with seed {seed}"
            )

    return {
        "seed": seed,
        "score": game.campus_score(),
        "won": game.has_won(),
        "total_demand": game.total_demand,
        "total_unmet": game.total_unmet
    }


def purchase_resources(game):

    reserve = 100

    spending_budget = max(
        0,
        game.budget - reserve
    )

    spending_budget = min(spending_budget, 200)

    units_per_resource = int(
        spending_budget //
        (const.COST_PER_RESOURCE_UNIT * len(const.RESOURCES))
    )

    if units_per_resource <= 0:
        return

    for resource in const.RESOURCES:

        game.buy_resources(
            resource,
            units_per_resource
        )


def select_buildings(game):

    building_scores = []

    for name, building in game.buildings.items():

        total_stock = sum(building.stock.values())

        building_scores.append(
            (name, total_stock)
        )

    building_scores.sort(key=lambda item: item[1])

    selected = []

    for name, stock in building_scores[:const.MAX_STOPS]:

        selected.append(name)

    return selected

def equal_strategy(game):

    purchase_resources(game)

    selected = select_buildings(game)

    while selected:

        route = game.calculate_route(selected)

        if route is not None:

            path, distance, cost = route

            if cost <= game.budget:
                break

        selected.pop()

    if not selected:
        return {}

    allocation = {}

    for building in selected:
        allocation[building] = {}

    for resource in const.RESOURCES:

        available = game.inventory[resource]

        equal_amount = available // len(selected)

        remainder = available % len(selected)

        for i, building in enumerate(selected):

            amount = equal_amount

            if i < remainder:
                amount += 1

            if amount > 0:
                allocation[building][resource] = amount

    allocation = {
        building: resources
        for building, resources in allocation.items()
        if resources
    }

    while allocation:

        route = game.calculate_route(list(allocation.keys()))

        if route is not None:

            path, distance, cost = route

            if cost <= game.budget:
                return allocation

        allocation.popitem()

    return {}

def ai_strategy(game):

    purchase_resources(game)

    selected = select_buildings(game)

    if not any(game.inventory.values()):
        return {}

    if game.budget < const.ADVISOR_FEE:
        return {}

    while selected:

        route = game.calculate_route(selected)

        if route is not None:

            path, distance, cost = route

            if cost + const.ADVISOR_FEE <= game.budget:
                break

        selected.pop()

    if not selected:
        return {}

    original_budget = game.budget

    allocation = game.askAdvisor(selected)

    if not allocation:
        game.budget = original_budget
        return {}

    if not game.validate_allocation(allocation):
        game.budget = original_budget
        return {}

    route = game.calculate_route(list(allocation.keys()))

    if route is None or route[2] > game.budget:
        game.budget = original_budget
        return {}

    return allocation

def run_simulations(num_runs=200):

    equal_results = []
    ai_results = []

    for seed in range(1, num_runs + 1):

        equal_result = run_game(seed, equal_strategy)

        ai_result = run_game(seed, ai_strategy)

        equal_results.append(equal_result)

        ai_results.append(ai_result)

        if seed % 10 == 0:

            print(
                f"Completed {seed}/{num_runs} "
                f"simulations per strategy"
            )

    return equal_results, ai_results

def calculate_statistics(results):

    scores = [
        result["score"]
        for result in results
    ]

    wins = sum(
        1 for result in results
        if result["won"]
    )

    return {
        "average": statistics.mean(scores),
        "best": max(scores),
        "worst": min(scores),
        "std_dev": statistics.pstdev(scores),
        "win_rate": (wins / len(results)) * 100
    }

def display_results(equal_results, ai_results):

    equal = calculate_statistics(equal_results)

    ai = calculate_statistics(ai_results)

    print("\n" + "=" * 60)
    print("MONTE CARLO SIMULATION RESULTS".center(60))
    print("=" * 60)

    print(f"Games per strategy: {len(equal_results)}")
    print(f"Total games: {len(equal_results) + len(ai_results)}")
    print(f"Random seeds: 1 - {len(equal_results)}")

    print("-" * 60)

    print(f"{'Metric':<24}{'Equal':<18}{'AI':<18}")

    print("-" * 60)

    for label, key in [
        ("Average Score (%)", "average"),
        ("Best Score (%)", "best"),
        ("Worst Score (%)", "worst"),
        ("Standard Deviation", "std_dev"),
        ("Win Rate (%)", "win_rate")
    ]:

        print(
            f"{label:<24}"
            f"{equal[key]:<18.2f}"
            f"{ai[key]:<18.2f}"
        )

    print("=" * 60)


def save_results(equal_results, ai_results):

    with open("simulation_results.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Seed",
            "Strategy",
            "Score",
            "Won",
            "Total Demand",
            "Unmet Demand"
        ])

        for strategy, results in [
            ("Equal Allocation", equal_results),
            ("AI Allocation", ai_results)
        ]:

            for result in results:

                writer.writerow([
                    result["seed"],
                    strategy,
                    result["score"],
                    result["won"],
                    result["total_demand"],
                    result["total_unmet"]
                ])

    print("\nResults saved to simulation_results.csv")

if __name__ == "__main__":

    equal_results, ai_results = run_simulations(20)

    display_results(equal_results, ai_results)

    save_results(equal_results, ai_results)