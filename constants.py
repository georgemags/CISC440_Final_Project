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



