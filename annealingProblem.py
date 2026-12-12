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
    def __init__(self, building_list):
        self.buildings = building_list # Building order.
        start = []
        for b in building_list:
            start.append(0)
        super().__init__(tuple(start))
    
    def actions(self, state):
        pass
    
    def result(self, state, action):
        pass
    
    
    # I was thinking maybe adding all four resources with weight 0.25 and then the path cost?
    def value(self, state):
        # fitness = 
        pass
