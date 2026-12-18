# Tommie Green Manager

A text-based campus sustainability game for CISC 440 (Artificial Intelligence). You play as the University of St. Thomas facilities crew and keep campus buildings stocked with resources over 10 rounds. The game runs on AI techniques from the course:

- **A\* search** plans delivery routes across the campus map.
- **A Bayesian network** predicts which buildings will see high demand.
- **Simulated annealing** powers an AI advisor that recommends how to split your inventory.
- **Monte Carlo simulation** compares the AI advisor against a simple baseline strategy.
- **Learning Mode** quizzes the player before and after a game and reports what they learned.

## Requirements

- Python 3.8 or newer (Anaconda is the easiest option, since it ships with the libraries below)
- `pandas`, `numpy`, `matplotlib`

```bash
pip install pandas numpy matplotlib
```

## Running the game

Run everything from the project folder, because `campus.py` loads the CSV files with relative paths.

```bash
python main.py
```

The main menu has five options:

| Option | What it does |
|---|---|
| 1. Play Game | Play the full 10-round game |
| 2. Simulation Mode | Run the Monte Carlo comparison (10 or 200 games per strategy) |
| 3. Instructions | Show the rules and the scoring |
| 4. Learning Mode | Pre-quiz, then play the game, then post-quiz, then a learning report |
| 5. Exit | Quit |

## How to play

You start with **$1,000** and earn **$120** each round. Each round you can:

1. **Purchase resources** (trash bags, lightbulbs, cleaning supplies and school supplies) at $10 per unit.
2. **Allocate resources** to up to 5 buildings. A\* plans the route from the ARC and back, and each meter traveled costs $0.10.
3. **Upgrade a building** for $100. Buildings at level 3 or higher count as high efficiency, which lowers their chance of high demand.
4. **Ask the AI advisor** for $25. It runs simulated annealing to suggest an allocation for the buildings you pick, and it also shows the Bayesian demand forecast.
5. **Answer a sustainability question** (one per round). A correct answer earns bonus resources.
6. **Advance the round.** Deliveries happen, then each building uses resources according to its demand.

**Score** is the percentage of total campus demand that was met. You win if your score is **65% or higher** after round 10. All tunable values are in [constants.py](constants.py).

## Project structure

### Game (Part 1)

| File | Purpose |
|---|---|
| [main.py](main.py) | Menus and the game loop (entry point) |
| [game.py](game.py) | `GameState` and `Building`: budget, inventory, rounds and scoring |
| [constants.py](constants.py) | Game settings (budget, costs, thresholds, rounds) |
| [campus.py](campus.py) | Loads the campus graph and computes Haversine distances between buildings |
| [improvedBuildingCoordinates.csv](improvedBuildingCoordinates.csv), [improvedBuildingEdges.csv](improvedBuildingEdges.csv) | Campus building coordinates and walkway connections |
| [routing.py](routing.py) | `RouteProblem`: A\* delivery routing across multiple stops |
| [demandPrediction.py](demandPrediction.py) | Bayesian network for demand (CampusEvent, HighEfficiency, HighDemand) |
| [annealingProblem.py](annealingProblem.py) | `AllocationProblem`: the state space for simulated annealing |
| [advisor.py](advisor.py) | AI advisor that runs simulated annealing and returns an allocation |
| [questionBank.py](questionBank.py) | In-game sustainability questions and their rewards |
| [search1.py](search1.py), [search2.py](search2.py), [bayesian.py](bayesian.py) | Course-provided libraries for local search, graph search and Bayesian networks |

### Simulation (Part 2)

| File | Purpose |
|---|---|
| [simulation.py](simulation.py) | Monte Carlo runs comparing **Equal Allocation** with **AI Allocation** (Bayesian network plus simulated annealing) |
| [simulation_results.csv](simulation_results.csv) | Saved results of the full 200-game run (seed, strategy, score, win, demand) |

### Learning Mode (Part 3)

| File | Purpose |
|---|---|
| [learning.py](learning.py) | Learning Mode flow: pre-quiz, game, post-quiz, report. Results are saved to `learning_results/` |
| [quizBank.py](quizBank.py) | Pre-quiz and post-quiz questions, tagged by topic |
| [learningBayes.py](learningBayes.py) | Bayesian estimate of topic mastery and study recommendations |
| [learningChart.py](learningChart.py) | Text and PNG charts of pre-quiz vs. post-quiz scores |
| [learningProfiles.py](learningProfiles.py) | Simulated low, medium and high knowledge players, used to check Learning Mode |

## Tests

The tests use `unittest`:

```bash
python -m unittest test_bayesian test_advisor test_learning
```

To run the simulated-player checks for Learning Mode, which print PASS or FAIL for each check:

```bash
python learningProfiles.py
```

## Team

- **Ben**: project skeleton, campus graph and A\* routing
- **Sean**: Bayesian network, game logic and Monte Carlo simulation
- **George**: simulated annealing and the AI advisor
- **Barisua**: Learning Mode (Part 3) 
