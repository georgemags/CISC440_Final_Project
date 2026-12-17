import campus
import constants as const
import random
import annealingProblem as ap
import routing
import demandPrediction as dp
from questionBank import QuestionBank
from advisor import Advisor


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
    
    def upgrade(self):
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
        
        self.total_demand = 0
        self.total_unmet = 0

        self.question_bank = QuestionBank()
        self.question_answered = False

        self.advisor = Advisor()

        for r in const.RESOURCES:
            self.inventory[r] = 0
        self.buildings = {}
        for name in routing.REACHABLE_BUILDINGS:
            self.buildings[name] = Building(name, level=1)
        self.start_round()

    def start_round(self):
        self.question_answered = False
        
        self.campus_event = dp.generate_campus_event(self.rng)

        self.predictions = dp.predict_all_buildings(
            self.buildings,
            self.campus_event
        )
    
    # Tenative method definitions; use or remove or replace; up to you.
    def buy_resources(self, resource, amount):

        if self.game_over():
            return False

        if resource not in self.inventory:
            return False

        if type(amount) is not int or amount <= 0:
            return False

        cost = amount * const.COST_PER_RESOURCE_UNIT

        if self.budget < cost:
            return False

        self.budget -= cost

        self.inventory[resource] += amount

        return True

    def allocate_resources(self, building_name, resource, amount):

        if building_name not in self.buildings:
            return False

        if resource not in self.inventory:
            return False

        if type(amount) is not int or amount <= 0:
            return False

        if self.inventory[resource] < amount:
            return False

        self.inventory[resource] -= amount

        self.buildings[building_name].receive(resource, amount)

        return True

    def calculate_route(self, buildings):

        if not buildings:
            return ([], 0, 0)

        if len(buildings) > const.MAX_STOPS:
            return None

        for building in buildings:
            if building not in self.buildings:
                return None

        result = routing.planned_route(buildings)

        if result is None:
            return None

        path, distance, cost = result

        return path, distance, round(cost, 2)
         

    def validate_allocation(self, allocation):

        required = {}

        for resource in const.RESOURCES:
            required[resource] = 0

        for building_name, resources in allocation.items():

            if building_name not in self.buildings:
                return False

            if not resources:
                return False

            for resource, amount in resources.items():

                if resource not in self.inventory:
                    return False

                if type(amount) is not int or amount <= 0:
                    return False

                required[resource] += amount

        for resource in required:

            if required[resource] > self.inventory[resource]:
                return False

        return True
    
    def buy_upgrades(self, building_name, cost):

        building = self.buildings[building_name]

        if cost < 0 or self.budget < cost:
            return False

        if building.upgrade():
            self.budget -= cost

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

                self.total_demand += amount

                unmet += building.apply_demand(
                    resource,
                    amount
                )

        self.total_unmet += unmet

        return unmet

    def campus_score(self):

        if self.total_demand == 0:
            return None

        score = (
            (1 - self.total_unmet / self.total_demand) * 100
        )

        return score
    
    def advanceRound(self, allocation): # Advance the game to the next round

        if self.game_over():
            return False

        if not self.validate_allocation(allocation):
            return False

        buildings = list(allocation.keys())

        route = self.calculate_route(buildings)

        if route is None:
            return False

        path, distance, cost = route

        if self.budget < cost:
            return False

        self.budget = round(self.budget - cost, 2)

        for building_name, resources in allocation.items():

            for resource, amount in resources.items():

                self.allocate_resources(
                    building_name, resource, amount
                )
        self.random_events()

        self.round += 1

        if not self.game_over():

            self.budget += const.PAYCHECK

            self.start_round()

        return True
        
    def game_over(self):

        return self.round > const.MAX_ROUNDS

    def has_won(self):

        if not self.game_over():
            return False

        return self.campus_score() >= const.TARGET_SCORE 
       
    # The idea is that you'll input a number (has to be lower than the limit 200 in advisor.py)
    # and the advisor will tell you what running simulated annealing that many times will cost you.
    # You can then confirm if you want to do that, and if you do, it'll advance the game to the next round.
    def askAdvisor(self, chosen_buildings):

        if not chosen_buildings:
            return None

        if len(chosen_buildings) > const.MAX_STOPS:
            return None

        for building in chosen_buildings:

            if building not in self.buildings:
                return None

        if self.budget < const.ADVISOR_FEE:
            return None

        allocation = self.advisor.payFor(
            self,
            chosen_buildings
        )

        return allocation
    
    # Function for the UI display for the user
    def displayState(self):
        print("\n" + "-" * 60)
        print("Building information".center(60))
        print("-" * 60)

        for name, building in self.buildings.items():

            print(f"\n{name:<25} | Level: {building.level}")
            print("-" * 60)

            for resource, amount in building.stock.items():

                resource_name = resource.replace("_", " ").title()

                print(f"    {resource_name:<25} | Stock: {amount}")


## testing 

if __name__ == "__main__":

    print("\nTesting Complete Game")

    game = GameState(seed=100)

    while not game.game_over():

        current_round = game.round

        success = game.advanceRound({})

        if not success:
            print("Error advancing round")
            break

        print(f"\nRound {current_round}")
        print(f"Budget: ${game.budget:.2f}")
        print(f"Total Demand: {game.total_demand}")
        print(f"Total Unmet: {game.total_unmet}")
        print(f"Campus Score: {game.campus_score():.2f}%")

    print("\n========================")
    print("GAME OVER")
    print("========================")

    print(f"Final Score: {game.campus_score():.2f}%")

    if game.has_won():
        print("You Win!")
    else:
        print("You Lose!")