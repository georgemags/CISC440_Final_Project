from game import GameState
import constants as const

def main_menu():

    print("\n" + "=" * 60)
    print("UST Campus Resource Manager".center(60))
    print("=" * 60)

    print("\n[1] Play Game")
    print("[2] Simulation Mode")
    print("[3] Instructions")
    print("[4] Exit")

    print("\n" + "=" * 60)

    choice = input("Enter your choice: ").strip()

    return choice

def instructions():

    print("\n" + "=" * 60)
    print("How To Play".center(60))
    print("=" * 60)

    print("\nOBJECTIVE")
    print("Manage campus resources and maintain sustainability.")

    print(f"\nYou have {const.MAX_ROUNDS} rounds to play.")

    print(f"Reach a final sustainability score of "
          f"{const.TARGET_SCORE}% or higher to win.")

    print("\nGAME RULES")

    print(f"- Starting budget: ${const.START_BUDGET}")
    print(f"- Income per new round: ${const.PAYCHECK}")
    print(f"- Resource cost: ${const.COST_PER_RESOURCE_UNIT} per unit")
    print(f"- Maximum delivery stops: {const.MAX_STOPS}")
    print(f"- Building upgrade cost: ${const.UPGRADE_COST}")

    print("\nRESOURCES")

    for resource in const.RESOURCES:
        print("-", resource.replace("_", " ").title())

    print("\nSTRATEGY")

    print("- Purchase resources using your budget.")
    print("- Deliver resources to buildings in need.")
    print("- Upgrade buildings to improve efficiency.")
    print("- Answer sustainability questions for rewards.")
    print("- Save enough money for transportation costs.")
    print("- Use the AI advisor to help allocate resources.")

    print("\nSCORING")

    print("Your score represents the percentage of total")
    print("campus resource demand successfully satisfied.")

    print("\n" + "=" * 60)

    input("Press Enter to return to the main menu...")

def display_game(game):

    print("\n" + "=" * 60)
    print("UST Campus Resouce Manager".center(60))
    print("=" * 60)

    print(f"Round: {game.round}/{const.MAX_ROUNDS}")
    print(f"Budget: ${game.budget:.2f}")

    score = game.campus_score()

    if score is None:
        print("Sustainability Score: N/A")
    else:
        print(f"Sustainability Score; {score:.2f}%")

    print(f"Target Score: {const.TARGET_SCORE}")

    if game.campus_event:
        print("Campus Event: YES")
    else: 
        print("Capus Event: NO")

    print("=" * 60)

    print("\nResource Inventory")
    print("-" * 60)

    for resource, amount in game.inventory.items():

        name = resource.replace("_", " ").title()

        print(f"{name:<30}{amount}")

    print("\n" + "=" * 60)


def action_menu():

    print("Player Actions")
    print("-" * 60)

    print("[1] Purchase Resources")
    print("[2] Allocate Resources")
    print("[3] Upgrade Building")
    print("[4] View Building Statistics")
    print("[5] Ask AI Advisor")
    print("[6] Sustainability Question")
    print("[7] Advance Round")
    print("[8] Restart Game")
    print("[9] Return to Main Menu")

    print("=" * 60)

    choice = input("Enter your action: ").strip()

    return choice



def gamePlay():

    game = GameState()

    while not game.game_over():

        display_game(game)

        choice = action_menu()

        if choice == "1":
            print("Purchase Resources")

        elif choice == "2":
            print("Allocate Resources")

        elif choice == "3":
            print("Upgrade Building")

        elif choice == "4":
            game.displayState()

        elif choice == "5":
            print("AI Advisor")

        elif choice == "6":
            print("Sustainability Question")

        elif choice == "7":
            game.advanceRound({})

        elif choice == "8":
            game = GameState()
            print("\nGame restarted!")

        elif choice == "9":
            return

        else:
            print("\nInvalid action. Please enter 1-9.")

        input("\nPress Enter to continue...")

    print("\n" + "=" * 60)
    print("GAME OVER".center(60))
    print("=" * 60)

    print(f"Final Score: {game.campus_score():.2f}%")

    if game.has_won():
        print("Congratulations! You Win!")
    else:
        print("You Lose! Try again.")

    input("\nPress Enter to return to the main menu...")


def simulator():
    print("\nStarting Simulation...")

def main():

    while True:

        choice = main_menu()

        if choice == "1":
            gamePlay()

        elif choice == "2":
            simulator()

        elif choice == "3":
            instructions()

        elif choice == "4":
            print("\nThank for playing! ")

        else: 
            print("\nInvalid choice. Please enter 1-4")

if __name__ == "__main__":
    main()