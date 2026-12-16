import pandas as pd
import math
import matplotlib.pyplot as plt
import constants as const

# Handles campus-related stuff; building data, connections, etc.

# Make sure to use Anaconda Python otherwise pandas won't be prebuilt in.
# These .csvs were edited to remove the MusicBuilding and LorasHall (Loras Hall was demolished) and some connections (not much) were added.
# For instance, Ireland Hall is not an island anymore. Minneapolis campus buildings (Terrace and Law School) are no longer connected to any
# building on the main St. Paul campus. As for the connections made, buildings that have a physical connection (such as the underground tunnels) 
# were given edges.
buildings_df = pd.read_csv("improvedBuildingCoordinates.csv") # Edited copy.
edges_df = pd.read_csv("improvedBuildingEdges.csv") # Edited copy. Terrace and Law School are an intentionally an island (They're on the Minneapolis campus.) for demonstrative purposes.

# Dictionary map building names to their respective values.
BUILDING_COORDINATES = dict(zip(buildings_df['Building'], zip(buildings_df['Latitude'], buildings_df['Longitude'])))

# This part gets the distance between two buildings in meters from their global coordinates using the Haversine formula.
EARTH_RADIUS_METERS = 6371000 # Earth's average radius in meters.
def distBetweenBuildings(building1, building2): 
    x1, y1 = BUILDING_COORDINATES[building1]
    x2, y2 = BUILDING_COORDINATES[building2]
    
    phi1, phi2 = math.radians(x1), math.radians(x2)
    phi_difference = math.radians(x2 - x1)
    lambda_difference = math.radians(y2 - y1)
    a = math.sin(phi_difference/2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(lambda_difference / 2) ** 2
    return 2 * EARTH_RADIUS_METERS * math.asin(math.sqrt(a))

# Distance (in meters) between each building.
campus_map = {}
for b in BUILDING_COORDINATES:
    campus_map[b] = []
for s, t in zip(edges_df['Source'], edges_df['Target']):
    d = distBetweenBuildings(s, t)
    campus_map[s].append((t, d))
    campus_map[t].append((s, d))
    
def build_graph(building_coordinates, k):
    graph = {}
    for building1 in building_coordinates:
        distances = [
            (building2, distBetweenBuildings(building1, building2)) 
            for building2 in building_coordinates 
            if building2 != building1]
        distances.sort(key = lambda x: x[1]) # Sort in ascending order.
        graph[building1] = [neighbor for neighbor, dist in distances[:k]]
    return graph

# Plot the buildings on a graph.
def plot_buildings_graph(building_coordinates, graph, title="GRAPH"):
    plt.figure(figsize=(10, 8))

    # Draw edges
    for building in campus_map:
        lat1, lon1 = building_coordinates[building]
        for neighbor, dist in campus_map[building]:
            lat2, lon2 = building_coordinates[neighbor]
            plt.plot([lon1, lon2], [lat1, lat2], alpha=0.5)

    # Draw nodes
    for building in building_coordinates:
        lat, lon = building_coordinates[building]
        plt.scatter(lon, lat)
        plt.text(lon + 0.00005, lat + 0.00005, building, fontsize=8)

    plt.title(title)
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.grid(True)
    plt.show()

K = 3
GRAPH = build_graph(BUILDING_COORDINATES, 3)
# Uncomment if you want the graph.
# plot_buildings_graph(BUILDING_COORDINATES, GRAPH, title="BUILDINGS")
