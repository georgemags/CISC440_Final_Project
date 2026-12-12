import campus
import constants as const
import random
import annealingProblem as ap
import routing


class Building:
    def __init__(self, name):
        self.name = name
        self.points = 100 # Start off with 100 points. Points are single "convenience" value. They're made by the weights of the four resources.
        self.upgrade_levels = {}
        for r in const.RESOURCES:
            self.upgrade_levels[r] = 0
            
    # Based on the random demand level thingy.
    def apply_demand(self, resource, amount):
        pass
    
    def receive(self, resource, units):
        pass
    
    def upgrade(self, resource):
        pass

# Actual game itself.
class GameState:
    def __init__(self, seed=None):
        self.seed = seed # Because the game will use simulated annealing for allocating resources, seed is needed for repeatable testing.
        self.rng = random.Random(seed)
        self.round = 1 # Start of the game.
        self.budget = const.START_BUDGET
        self.inventory = {}
        for r in const.RESOURCES:
            self.inventory[r] = 0
        self.buildings = {}
        for name in routing.REACHABLE_BUILDINGS:
            self.buildings[name] = Building(name)
        
    # Tenative method definitions; use or remove or replace; up to you.
    def buy_resources(self, resource, amount):
        pass
        
    def buy_upgrades(self, building_name, resource):
        pass
    def random_events(self):
        pass
    def advanceRound(self, allocation): # Advance the game to the next round
        pass
    def game_over(self):
        pass
    # The idea is that you'll input a number (has to be lower than the limit 200 in advisor.py)
    # and the advisor will tell you what running simulated annealing that many times will cost you.
    # You can then confirm if you want to do that, and if you do, it'll advance the game to the next round.
    def askAdvisor(self):
        pass
    # Function for the UI display for the user
    def displayState(self):
        pass
