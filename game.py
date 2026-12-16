import campus
import constants as const
import random
import annealingProblem as ap
import routing
import demandPrediction as dp


class Building:
    def __init__(self, name, level):
        self.name = name
        self.stock = {}
        for r in const.RESOURCES:
            self.stock[r] = 25 # Start off with 25 units of each resource in stock.
        self.level = level

    # Based on the random demand level thingy.
    def apply_demand(self, resource, amount):

        used = min(self.stock[resource], amount)

        self.stock[resource] -= used

        return amount - used

    @property
    def points(self):
        total_points = 0
        for r in self.stock:
            total_points += self.stock[r]
        return round(total_points / len(const.RESOURCES)) # Average of all the resources rounded to the nearest integer.
    
    def receive(self, resource, units):

        if units < 0:
            raise ValueError("Cannot receive negative resources")

        self.stock[resource] += units
    
    def upgrade(self, cost):
        if self.level >= const.LEVELS:
            return False

        self.level += 1
        return True

# Actual game itself.
# NOTE: Assuming that an unnamed crew is choosing the five buildings to visit per round, routing.py WILL LIKELY NEED TO BE CHANGED so that the crew prioritizes buildings 
# that are in DESPERATE need of resources (they shouldn't just ignore buildings that need resources just because others are closer, for instance) while still
# trying to minimize the total distance traveled.
#
# The idea over all is hitting "advanceRound" (a button or confirmation in the UI to run) sets the next game state. The player will see:
# their resource inventory, their budget, the five buildings the crew is choosing to visit, and EVERY building's relevant statistics (points, level, resources, etc.).
# From here, the game state is held until the player confirms that they want to advance to the next round (even if they do literally nothing).
#
# Before the player chooses to advance to the next round, they can choose to use their budget to buy resources, upgrade a building's level, or ask the advisor
# how they should allocate their resources to the five chosen buildings. The advisor advances the game state themselves if the player chooses to pay them and
# let them allocate the resources for them. (If the advisor didn't automatically advance to the next state, the player could pay him and then just overrule his decision.)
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
            self.buildings[name] = Building(name, level=1)
        self.start_round()

    def start_round(self):
        self.campus_event = dp.generate_campus_event(self.rng)

        self.predications = dp.predict_all_buildings(
            self.buildings,
            self.campus_event
        )
    
    # Tenative method definitions; use or remove or replace; up to you.
    def buy_resources(self, resource, amount):
        pass
        
    def buy_upgrades(self, building_name, resource):
        building = self.buildings[building_name]

        if cost < 0 or self.budget < cost: 
            return False

        if building.upgrade():
            self.budget -= const

            self.predictions = dp.predict_all_buildings(
                self.buildings,
                self.campus_event
            )

            return True
        return False

    def random_events(self):

        unmet = 0

        for building in self.buildings.values():

            for resource in const.RESOURCES:

                amount = dp.generate_actual_demand(
                    building.level,
                    self.campus_event,
                    self.rng
                )

                enmet += building.apply_demand(
                    resource,
                    amount
                )

            return unmet
    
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
    for name, building in self.buildings.items():
        print(f"Building: {name}, Points: {building.points}, Level: {building.level}")

        for r in building.stock:
            print(f"Resource: {r}, Stock: {building.stock[r]}")


## testing 

if __name__ == "__main__":

    game = GameState(seed=100)

    building = game.buildings["ARC"]

    print("Round:", game.round)
    print("Campus Event:", game.campus_event)

    print("\nStarting Resources:")
    print(building.stock)

    print("\nStarting Points:")
    print(building.points)

    print("\nBayesian Predictions:")
    print(game.predictions["ARC"])

    unmet = game.random_events()

    print("\nResources After Demand:")
    print(building.stock)

    print("\nUpdated Points:")
    print(building.points)

    print("\nTotal Campus Unmet Demand:")
    print(unmet)

    print("\nTesting Building Efficiency")

low_level = dp.predict_demand(5, True)

high_level = dp.predict_demand(15, True)

print(f"Level 5 expected demand: {low_level:.2f}")
print(f"Level 15 expected demand: {high_level:.2f}")