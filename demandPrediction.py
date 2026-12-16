from bayesian import BayesNet
import constants as const
import random

net = BayesNet()

# creating a reuable prediction function
def predict_high_demand(building_level, campus_event):

    high_efficiency = building_level >= const.EFFICIENCY_THRESHOLD

    evidence = {
        "CampusEvent": campus_event,
        "HighEfficiency": high_efficiency
    }

    result = net.ask("HighDemand", evidence)

    return result[True]

# predicing demand
def predict_demand(building_level, campus_event):

    high_probability = predict_high_demand(
        building_level,
        campus_event)

    normal_probability = 1 - high_probability

    expected_demand = (
        high_probability * const.HIGH_DEMAND + 
        normal_probability * const.NORMAL_DEMAND
    )

    return expected_demand

# Creating a random campus event
def generate_campus_event(rng):

    event_probability = net.probability("CampusEvent")[True]

    return rng.random() < event_probability

# Create actual resource demand
def generate_actual_demand(building_level, campus_event, rng):

    high_probability = predict_high_demand(
        building_level, campus_event
    )

    if rng.random() < high_probability:
        return const.HIGH_DEMAND

    return const.NORMAL_DEMAND

def predict_all_buildings(buildings, campus_event):

    predictions = {}

    for name, building in buildings.items():

        expected = predict_demand(
            building.level, campus_event
        )

        predictions[name] = {}

        for resource in const.RESOURCES:

            predictions[name][resource] = expected

    return predictions

# Campus event Boolean node update to .2 for True
net.add("CampusEvent", [], .2)

# Adding highefficiency with a probability of .5
net.add("HighEfficiency", [], .5)

# Campus Event is the parten of HIghOccupancy
net.add("HighOccupancy", ["CampusEvent"],{
    True: .8,
    False: .3
})

# Adding highdemand as a child of HighOccupany and high efficiency
net.add("HighDemand", ["HighOccupancy", "HighEfficiency"],{
        (True, True): .4,
        (True, False): .85,
        (False, True): .1,
        (False, False): 0.3})


# testing section
if __name__ == "__main__":

    import random

    rng = random.Random(100)

    building_level = 5

    for round_num in range(1, 11):

        event = generate_campus_event(rng)

        probability = predict_high_demand(
            building_level, event
        )

        prediction = predict_demand(
            building_level, event
        )

        actual = generate_actual_demand(
            building_level, event, rng
        )

        print(f"Round: {round_num}")
        print(f"Campus Event: {event}")
        print(f"High Demand Probability: {probability:.1%}")
        print(f"Predicted Demand: {prediction:.2f}")
        print(f"Actual Demand: {actual}")
        print("--------------------------------")