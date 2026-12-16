import search1 # There are two search.pys for some reason, so they were both renamed. search1 contains local search algorithms.
import search2 # search2 contains full pathfinding algorithms. (A*, UCS, Depth, etc.)
import math
import random

import campus
import constants as const
import advisor

# To do: Implement upgrade themselves, benefits, budget, etc / whatever used in the game itself and add simulated annealing.

# Used for simulated annealing.
class AllocationProblem(search1.Problem):
    def __init__(self, building_list, levels, inventory, predicted_demand):
        self.buildings = building_list # Building order; the five chosen stops that the crew chose to visit.
        self.levels = levels # The maximum level of upgrades that can be done for each building.
        self.inventory = inventory # Player's current inventory.
        
        # Because the building's level lowers how harsh a building's demand can randomly need the next round,
        # the advisor should thus take into account each building's level when they suggest resource allocation to
        # the five buildings. 
        # 
        # Ergo, by knowing what a "typical" demand spike is for each building level, the advisor can make a better 
        # allocation suggestion.
        self.predicted_demand = predicted_demand
        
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
        return acts
    
    def result(self, state, action):
        todo, b, r = action
        grid = [list(row) for row in state]
        if todo == "add":
            grid[b][r] += 1
        if todo == "remove":
            grid[b][r] -= 1
        return tuple(tuple(row) for row in grid)
    
    
    # I was thinking maybe adding all four resources with weight 0.25 and then the path cost?
    def value(self, state):
        need = 0 # Building has a shortage of resources.
        for i in range(len(self.buildings)):
            building = self.buildings[i]
            
            # NEEDS IMPLEMENTATION
            # This is gonna need attention; because the "levels" represents an upgrade a building has (up to 20, the LEED Platinum Level; the max level)
            # the random generated demand will be considerably lower. In other words, this implmentation depends on HOW the random demand is
            # generated: if the advisor has a somewhat reliable way to PREDICT the demand (Bayesian network?) then the advisor can make a
            # better allocation.
            for j in range(len(const.RESOURCES)):
                pass
        pass
