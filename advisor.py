import constants as const
import routing
from search1 import exp_schedule, simulated_annealing
from annealingProblem import AllocationProblem


class Advisor:
    def __init__(self, fee=const.ADVISOR_FEE):
        self.fee = fee
        
    def payFor(self, game, chosen_buildings):
        if game.budget < self.fee:
            return None                       
        game.budget -= self.fee

        current_stock = {name: dict(game.buildings[name].stock) for name in chosen_buildings}
        levels = [game.buildings[name].level for name in chosen_buildings]

        rounds_left = const.MAX_ROUNDS - game.round + 1
        problem = AllocationProblem(chosen_buildings, levels, dict(game.inventory),
                            game.predictions, current_stock, rounds_left)
        best = simulated_annealing(problem, exp_schedule(k=5, lam=0.03, limit=const.LIMIT))
        return self.to_allocation(chosen_buildings, best)
    
    def to_allocation(self, chosen_buildings, state):
        allocation = {}
        for b in range(len(chosen_buildings)):
            name = chosen_buildings[b]
            resources = {}
            for r in range(len(const.RESOURCES)):
                if state[b][r] > 0:                          
                    resources[const.RESOURCES[r]] = state[b][r]
            if resources:                              
                allocation[name] = resources
        return allocation
if __name__ == "__main__":
    from game import GameState
    game = GameState(seed=1)
    for r in const.RESOURCES:
        game.buy_resources(r, 5)
    advisor = Advisor()
    plan = advisor.payFor(game, ["ARC", "Library", "OSS"])
    print("Advice:", plan)
    print("Budget after fee:", game.budget)
    print("Advance OK?", game.advanceRound(plan))