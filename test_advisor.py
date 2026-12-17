import random
import unittest

import constants as const
from advisor import Advisor
from annealingProblem import AllocationProblem
from game import GameState
from search1 import exp_schedule, simulated_annealing

def only_trash(amount):
    """A per-resource dict with `amount` trash bags and 0 of everything else."""
    return {r: (amount if r == "trash_bags" else 0) for r in const.RESOURCES}


class TestAdvisor(unittest.TestCase):

    # Test 1: the building closest to running out should get the supplies.
    def test_needy_building_gets_supplies(self):
        random.seed(1)  # search1's simulated_annealing uses Python's global random
        game = GameState(seed=1)
        for r in const.RESOURCES:
            game.buy_resources(r, 5)
        game.buildings["Library"].stock = {r: 5 for r in const.RESOURCES}  # nearly empty

        plan = Advisor().payFor(game, ["ARC", "Library", "OSS"])

        for r in const.RESOURCES:
            self.assertEqual(plan["Library"][r], 5)
        self.assertNotIn("ARC", plan)
        self.assertNotIn("OSS", plan)
        self.assertTrue(game.advanceRound(plan))

    # Test 2: on a case small enough to check every option, SA finds the best one.
    def test_small_case_matches_brute_force(self):
        random.seed(2)
        buildings = ["A", "B"]
        inventory = only_trash(4)                            # 4 trash bags to hand out
        demand = {"A": only_trash(6), "B": only_trash(2)}    # A needs 6, B needs 2
        stock = {"A": only_trash(0), "B": only_trash(0)}     # both start empty
        problem = AllocationProblem(buildings, [1, 1], inventory, demand, stock, 1)

        # Brute force: try every way to split 4 trash bags between A and B.
        best_value, best_state = None, None
        for a in range(5):
            for b in range(5 - a):
                state = ((a, 0, 0, 0), (b, 0, 0, 0))
                v = problem.value(state)
                if best_value is None or v > best_value:
                    best_value, best_state = v, state

        sa_state = simulated_annealing(problem, exp_schedule(k=5, lam=0.03, limit=const.LIMIT))

        self.assertEqual(best_state, ((4, 0, 0, 0), (0, 0, 0, 0)))   # by hand: (6-4)^2 + 2^2 = 8
        self.assertEqual(best_value, -8)
        self.assertEqual(problem.value(sa_state), best_value)


if __name__ == "__main__":
    unittest.main()