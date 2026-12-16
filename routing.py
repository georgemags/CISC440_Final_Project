import campus
import constants as const
import search2

# Used for planning routes for distributing supplies.
class RouteProblem(search2.Problem):
    def __init__(self, initial, goal):
        super().__init__(initial, goal)
        
    def actions(self, state): # Neighbors from graph.
        current_building, remaining = state
        actions = []
        for dest, cost in campus.campus_map[current_building]:
            actions.append(dest)
        return actions
        
    def result(self, state, action):
        current_building, remaining = state
        new_remaining = []
        for building in remaining:
            if (building != action):
                new_remaining.append(building)
        return (action, tuple(new_remaining))
    
    def goal_test(self, state): # Was the goal node reached and are there no more remaining buildings to visit?
        current_building, remaining = state
        return (current_building == self.goal and len(remaining) == 0)
        
    def path_cost(self, c, state1, action, state2):
        return c + campus.distBetweenBuildings(state1[0], state2[0])
    
    def h(self, node):
        state = node.state
        current_building, remaining = state
        if (len(remaining) == 0):
            return campus.distBetweenBuildings(current_building, self.goal)
        worst = 0 
        for r in remaining:
            trip = campus.distBetweenBuildings(current_building, r) + campus.distBetweenBuildings(r, self.goal)
            if (trip > worst):
                worst = trip
        return worst
    
    # Just get all the names of the buildings only for a particular path.
def namesOfBuildingsInPath(goal):
    buildingNames = []
    for n in goal.path():
        buildingNames.append(n.state[0]) # The building names for each state.
    return buildingNames

# Planned building visitation route for providing updates/maintenence.
def planned_route(visits):
    problem = RouteProblem((const.STARTING_POINT, tuple(visits)), const.STARTING_POINT)
    result, return_metrics = search2.astar_search(problem, return_metrics=True)
    if result is None:
        return None # No route exists for this.
    path = namesOfBuildingsInPath(result)
    meters = result.path_cost
    return (path, meters, const.ROUTE_COST * meters)
        
# If the buildings on the Minneapolis campus were included, the game would be impossible to win.
REACHABLE_BUILDINGS = []
for building in campus.BUILDING_COORDINATES:
    if (planned_route([building]) is not None):
        REACHABLE_BUILDINGS.append(building)