import search1 # There are two search.pys for some reason, so they were both renamed. search1 contains local search algorithms.
import search2 # search2 contains full pathfinding algorithms. (A*, UCS, Depth, etc.)
import math
import random

import campus
import constants as const


# To do: Implement upgrade themselves, benefits, budget, etc / whatever used in the game itself and add simulated annealing.

# Used for simulated annealing.
class AllocationProblem(search1.Problem):
    def __init__(self, building_list, levels, inventory, predicted_demand, current_stock, rounds_left):
        self.buildings = building_list # Building order; the five chosen stops that the crew chose to visit.
        self.levels = levels # The maximum level of upgrades that can be done for each building.
        self.inventory = inventory # Player's current inventory.
        self.predicted_demand = predicted_demand # Expected demand per round from the Bayesian network: {building name: {resource: units}}.
        self.current_stock = current_stock # Each chosen building's stock right now: {building name: {resource: units}}.
        self.rounds_left = rounds_left # Rounds left in the game.
        
        start = [] 
        for b in building_list:
            units_for_building = [] # The number of units of each resource that will be allocated to this building.
            for r in const.RESOURCES:
                units_for_building.append(0) # All resources start at 0; advisor doesn't know what to hand out yet.
            start.append(tuple(units_for_building))
        super().__init__(tuple(start))
    
    def actions(self, state):
        acts = []
        num_b = len(self.buildings)
        num_r = len(const.RESOURCES)
        for r in range(num_r):
            used = sum(state[b][r] for b in range(num_b))
            limit = self.inventory[const.RESOURCES[r]]
            for b in range(num_b):
                if used < limit:
                    acts.append(("add", b, r))
                if state[b][r] > 0:
                    acts.append(("remove", b, r))
                    for b2 in range(num_b):
                        if b2 != b:
                            acts.append(("move", b, r, b2))
        return acts
    
    def result(self, state, action):
        todo = action[0]
        grid = [list(row) for row in state]
        if todo == "add":
            todo, b, r = action
            grid[b][r] += 1
        elif todo == "remove":
            todo, b, r = action
            grid[b][r] -= 1
        elif todo == "move":
            todo, b, r, b2 = action
            grid[b][r] -= 1
            grid[b2][r] += 1
        return tuple(tuple(row) for row in grid)
    
    
    def value(self, state):
        total_shortage = 0 # Building has a shortage of resources.
        for i in range(len(self.buildings)):
            building = self.buildings[i]
            for j in range(len(const.RESOURCES)):
                resource = const.RESOURCES[j]
                have = self.current_stock[building][resource] + state[i][j]
                need = self.predicted_demand[building][resource] * self.rounds_left
                if need > have:
                    total_shortage += (need - have) ** 2
        return -total_shortage
