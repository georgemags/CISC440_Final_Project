import constants as const
import routing
from search1 import exp_schedule, simulated_annealing

# defaultSchedule = exp_schedule(k=20, lam=0.01, limit=200)

class Advisor:
    def __init__(self, fee):
        self.fee = fee
        
    def payFor(self, advice):
        pass