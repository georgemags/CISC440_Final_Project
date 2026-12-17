# This is just for convenience; makes it easier to tell where MOST of our invented constants were made. 
# Not necessarily all of them are here if they make more sense to be elsewhere.

RESOURCES = ["trash_bags", "lightbulbs", "cleaning_supplies", "school_supplies"] # Invented resources; these must be maintained.
COST_PER_RESOURCE_UNIT = 10 # Ten dollars.
ROUTE_COST = 0.1 # Since the distance in meters is used for A*, using the meter values directly would make for absurdly high costs.
MAX_STOPS = 5 # Maximum stops that A* can do. It's not the best idea to go over 20+ buildings with 4 different resources.
START_BUDGET = 1000
PAYCHECK = 120 # The daily income the player gets every round.
STARTING_POINT = "ARC" # It's the closest thing to the PHP building; basically the home base for managing utilities.

LIMIT = 200 # Maximum number of iterations for simulated annealing; can be adjusted.
ADVISOR_FEE = 25 # Game assumption: cost to consult the simulated annealing advisor
# Level 5 is LEED Certified level, Level 10 is LEED Silver, Level 15 is LEED Gold, Level 20 is LEED Platinum.
LEVELS = 20

# Bayesian Network 
EFFICIENCY_THRESHOLD = 10
NORMAL_DEMAND = 2
HIGH_DEMAND = 6

# Game rules
MAX_ROUNDS = 10
UPGRADE_COST = 100
TARGET_SCORE = 65

# We can thus possibly look at another one of the databases provided if we use LEED levels.
# Five of our buildings are already LEED certified:
# ASC is LEED Gold, Frey Hall is LEED Platinum, SCC is LEED Gold, and Tommie North is LEED Silver.
# Depending on how we want to implement the random demand spikes that affect each building, we can have
# an inverse relationship between a building's level and its demand spike severity (higher level = lower random demand spike, 
# low level = higher random demand spike).