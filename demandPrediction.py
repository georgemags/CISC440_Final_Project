from bayesian import BayesNet

net = BayesNet()

def add(self, name, parentnames, cpt):
    net.add(name, parentnames, cpt)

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

if __name__ == "__main__":
    no_event = net.ask("HighDemand", {
        "CampusEvent": False,
        "HighEfficiency": False
    })

    event = net.ask("HighDemand",{
        "CampusEvent": True,
        "HighEfficiency": False
    })
    print(f"no event: {no_event[True]:.1%}")
    print(f"With event: {event[True]:.1%}")