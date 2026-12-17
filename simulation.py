from game import GameState

def run_game(seed):

    game = GameState(seed=seed)

    while not game.game_over():

        current_round = game.round

        game.advanceRound({})

        print(f"Round: {current_round}")
        print(f"Total Demand: {game.total_demand}")
        print(f"Unmet Demand: {game.total_unmet}")
        print(f"Score: {game_score()}")
        print("-----------------------------")

    return game.campus_score()

if __name__ == "__main__":

    final_score = run_game(100)

    print(f"Final Score: {final_score:.2f}%")