import unittest
import demandPrediction as dp
from game import GameState, Building

class TestBayesianNetwork(unittest.TestCase):

    def test_campus_event(self):
        no_event = dp.predict_high_demand(5, False)

        event = dp.predict_high_demand(5, True)

        self.assertAlmostEqual(no_event, 0.465)

        self.assertAlmostEqual(event, .74)

        self.assertAlmostEqual(event, no_event)

    def test_efficiency_reduces_demand(self):

        low_efficiency = dp.predict_high_demand(5, True)

        high_efficiency = dp.predict_high_demand(15, True)

        self.assertAlmostEqual(low_efficiency, .74)

        self.assertAlmostEqual(high_efficiency, .34)

        self.assertLess(high_efficiency, low_efficiency)

    def test_upgrade_updates_prediction(self):

        game = GameState(seed=100)

        for x in range(8):
            game.buy_upgrades("ARC", 100)

        self.assertAlmostEqual(game.buildings["ARC"].level, 9)

        before = game.predication["ARC"]["trash_bags"]

        upgraded = game.buy_upgrades("ARC", 100)

        after = game.predictions["ARC"]["trash_bags"]

        self.assertTrue(upgraded)

        self.assertEqual(game.buildings["ARC"].level, 10)

        self.assertEqual(game.budget, 100)

        self.assertAlmostEqual(before, 4.96)

        self.assertAlmostEqual(after, 3.36)

        self.assertLess(after, before)
    

if __name__ == "__main__":
    unittest.main()