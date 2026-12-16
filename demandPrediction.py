from bayesian import BayesNet
import constants as const

net = BayesNet()

def add(self, name, parentnames, cpt):
    net.add(name, parentnames, cpt)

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

# Campus event Boolean node update to .2 for True
net.add("CampusEvent", [], .2)

# Adding highefficiency with a probability of .5
net.add("HighEfficiency", [], .5)

# adding a edge from HighOccupnancy to Campus event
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

    scenarios = [
        (5, False),
        (5, True),
        (15, False),
        (15, True)
    ]

    for level, event in scenarios:

        probability = predict_high_demand(level, event)

        demand = predict_demand(level, event)

        print("Building Level:", level)
        print("Campus Event:", event)
        print(f"High Demand Probability: {probability:.1%}")
        print(f"Expected Demand: {demand:.2f}")
        print("--------------------------")