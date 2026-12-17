import random
import unittest

import constants as const
from advisor import Advisor
from annealingProblem import AllocationProblem
from game import GameState
from search1 import exp_schedule, simulated_annealing


class TestAdvisor(unittest.TestCase):

    def setUp(self):

        random.seed(100)

        self.game = GameState(seed=100)

        self.advisor = Advisor()

        self.buildings = ["OSS", "OEC", "Library"]

        for resource in const.RESOURCES:

            self.game.buy_resources(resource, 20)

    def test_valid_allocation(self):

        allocation = self.advisor.payFor(
            self.game,
            self.buildings
        )

        self.assertIsNotNone(allocation)

        self.assertTrue(
            self.game.validate_allocation(allocation)
        )

        for building in allocation:

            self.assertIn(building, self.buildings)

        for resource in const.RESOURCES:

            total = sum(
                resources.get(resource, 0)
                for resources in allocation.values()
            )

            self.assertLessEqual(
                total,
                self.game.inventory[resource]
            )

def test_insufficient_budget(self):

        self.game.budget = 0

        allocation = self.advisor.payFor(
            self.game,
            self.buildings
        )

        self.assertIsNone(allocation)

        self.assertEqual(self.game.budget, 0)
        
def test_annealing_improves_allocation(self):

    levels = [
        self.game.buildings[name].level
        for name in self.buildings
    ]

    stock = {
        name: {
            resource: 0
            for resource in const.RESOURCES
        }
        for name in self.buildings
    }

    problem = AllocationProblem(
        self.buildings,
        levels,
        dict(self.game.inventory),
        self.game.predictions,
        stock,
        5
    )

    initial_value = problem.value(problem.initial)

    result = simulated_annealing(
        problem,
        exp_schedule(k=5, lam=0.03, limit=const.LIMIT)
    )

    final_value = problem.value(result)

    print("\nInitial Value:", initial_value)
    print("Final Value:", final_value)

    self.assertGreater(final_value, initial_value)

def test_annealing_improves_allocation(self):

    levels = [
        self.game.buildings[name].level
        for name in self.buildings
    ]

    stock = {
        name: {
            resource: 0
            for resource in const.RESOURCES
        }
        for name in self.buildings
    }

    problem = AllocationProblem(
        self.buildings,
        levels,
        dict(self.game.inventory),
        self.game.predictions,
        stock,
        5
    )

    initial_value = problem.value(problem.initial)

    result = simulated_annealing(
        problem,
        exp_schedule(k=5, lam=0.03, limit=const.LIMIT)
    )

    final_value = problem.value(result)

    print("\nInitial Value:", initial_value)
    print("Final Value:", final_value)

    self.assertGreater(final_value, initial_value)


if __name__ == "__main__":
    unittest.main(verbosity=2)