import random
import unittest

import constants as const
from advisor import Advisor
from annealingProblem import AllocationProblem
from game import GameState
from search1 import exp_schedule, simulated_annealing