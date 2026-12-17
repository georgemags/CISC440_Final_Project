from game import GameState
import constants as const
import demandPrediction as dp
import learning 
import simulation

def main_menu():

    print("\n" + "=" * 60)
    print("UST Campus Resource Manager".center(60))
    print("=" * 60)

    print("\n[1] Play Game")
    print("[2] Simulation Mode")
    print("[3] Instructions")
    print("[4] Learning Mode")
    print("[5] Exit")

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
    print("UST Campus Resource Manager".center(60))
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
        print("Campus Event: NO")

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
    

    allocation = {}

    while not game.game_over():

        display_game(game)

        choice = action_menu()

        if choice == "1":
            purchase_menu(game)

        elif choice == "2":
            allocation_menu(game, allocation)

        elif choice == "3":
            upgrade_menu(game)

        elif choice == "4":
            game.displayState()

        elif choice == "5":
            advisor_menu(game, allocation)

        elif choice == "6":
            trivia_menu(game)

        elif choice == "7":
            success = game.advanceRound(allocation)

            if success:
                allocation.clear()
                print("\nRound completed successfully")

            else:
                print("\nUable to complete round")
                print("Check your inventory and transportation budget")


        elif choice == "8":
            game = GameState()
            allocation.clear()

            print("\nGame restarted!")

        elif choice == "9":
            return game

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
    return game


def purchase_menu(game):

    print("\n" + "=" * 60)
    print("Purchase Resouces".center(60))

    print("=" * 60)

    print(f"\nAvailable Budget: ${game.budget:.2f}")
    print(f"Cost per Unit: ${const.COST_PER_RESOURCE_UNIT:.2f}")

    print()

    for i, resource in enumerate(const.RESOURCES, start=1):

        name = resource.replace("_", " ").title()

        print(f"[{i}] {name}")

    print(f"[{len(const.RESOURCES) + 1}] Return")

    choice = input("\nSelect a resource: ").strip()

    if choice == str(len(const.RESOURCES) + 1):
        return

    if not choice.isdecimal():
        print("invalid selection")
        return

    choice = int(choice)

    if choice < 1 or choice > len(const.RESOURCES):
        print("Invalid resource selection.")
        return

    resource = const.RESOURCES[choice - 1]

    quantity = input("Enter quantity: ").strip()

    if not quantity.isdecimal() or int(quantity) <= 0:
        print("Invalid quantity.")
        return

    quantity = int(quantity)

    cost = quantity * const.COST_PER_RESOURCE_UNIT

    print(f"Total Cost: ${cost:.2f}")

    confirm = input("Confirm purchase? Y/N: ").strip().lower()

    if confirm == "y":

        if game.buy_resources(resource, quantity):

            print("\nPurchase successful")
            print(f"Remaining budget: ${game.budget:.2f}")

        else:
            print("\nPurchase failed. Not enough funds")


    else:
        print("\nPuchase cancelled")

def allocation_menu(game, allocation):

    while True:
        print("\n" + "=" * 60)
        print("Resouce Allocation".center(60))
        print("=" * 60)

        print(f"Available Budget: ${game.budget:.2f}")
        print(f"Delivery Stops: {len(allocation)}/{const.MAX_STOPS}")

        print("-" * 60)

        print("[1] Add Resouces")
        print("[2] View Delivery Plan")
        print("[3] remove Resouces")
        print("[4] remove building")
        print("[5] Clear Delivery Plan")
        print("[0] Return")
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_allocation(game, allocation)

        elif choice == "2":
            view_allocation(game, allocation)

        elif choice == "3":
            print("Remove Resources")

        elif choice == "4":
            print("Remove Building")

        elif choice == "5":

            confirm = input(
                "Clear delivery plan? Y/N: "
            ).strip().lower()

            if confirm == "y":
                allocation.clear()
                print("\nDelivery plan cleared.")

        elif choice == "0":
            return

        else:
            print("Invalid selection.")

        input("\nPress Enter to continue...")

def add_allocation(game, allocation):
    
    print("\n" + "=" * 60)
    print("Allocate Resources".center(60))
    print("=" * 60)

    buildings = list(game.buildings.keys())

    for i, building in enumerate(buildings, start=1):

        print(f"[{i}] {building}")

    print("[0] Return")

    choice = input ("\nSelect a building: ").strip()

    if choice == "0":
        return

    if not choice.isdecimal():
        print("Invalid Selection")
        return

    choice = int(choice)

    if choice < 1 or choice > len(buildings):
        print("Invalid building")
        return

    building_name = buildings[choice - 1]

    print(f"\nSelect Building: {building_name}")

    print(f"\n{'Resource':<25} {'Available':<15} {'Building Stock'}")
    print("-" * 60)

    for i, resource in enumerate(const.RESOURCES, start=1):

        name = resource.replace("_", " ").title()

        already_allocated = 0

        for resources in allocation.values():
            already_allocated += resources.get(resource, 0)

        player_stock = game.inventory[resource] - already_allocated

        building_stock = game.buildings[building_name].stock[resource]

        print(f"[{i}] {name:<21} {player_stock:<15} {building_stock}")

    choice = input("\nSelect a Resource: ").strip()

    if not choice.isdecimal():
        print("Invalid Selection")
        return

    choice = int(choice)

    if choice < 1 or choice > len(const.RESOURCES):
        print("Invalid resource")
        return
    

    resource = const.RESOURCES[choice - 1]

    quantity = input("Enter quantity: ").strip()

    if not quantity.isdecimal() or int(quantity) <= 0:
        print("Invalid quantity")
        return

    quantity = int(quantity)

    already_allocated = 0

    for resources in allocation.values():
        already_allocated += resources.get(resource, 0)

    available = game.inventory[resource] - already_allocated

    if quantity > available:
        print("Insufficient available inventory")
        print(f"Remaining available: {available}")

        return

    if building_name not in allocation:

        if len(allocation) >= const.MAX_STOPS:

            print("Maximum delivery stops reached")
            return
        allocation[building_name] = {}

    current_amount = allocation[building_name].get(resource, 0)

    allocation[building_name][resource] = (
        current_amount + quantity
    )

    print("\nAllocation added successsfully")

    print(f"Building: {building_name}")
    print(f"Resource: {resource}")
    print(f"Quantity added: {quantity}")

    view_allocation(game, allocation)


def view_allocation(game, allocation):

    if not allocation:
        print("\nNo deliveries currently scheduled.")
        return

    print("\nCurrent Delivery Plan")
    print("=" * 60)

    for building, resource in allocation.items():

        print(f"\n{building}")

        for item, amount in resource.items():

            name = item.replace("_", " ").title()

            print(f"  {name}: {amount}")

    route = game.calculate_route(list(allocation.keys()))

    if route is not None:

        path, distance, cost = route

        print("\nA* Delivery Route")
        print("-" * 60)

        print(" -> ".join(path))
        print(f"Distance: {distance:.2f} meters")
        print(f"Transportation Cost: ${cost:.2f}")

        if cost > game.budget:
            print("Warning: insufficient transportation budget")
    else:

        print("Unable to calculate a valid deliveery route")
    
def upgrade_menu(game):

    print("\n" + "=" * 60)
    print("Upgrade Building".center(60))
    print("=" * 60)

    print(f"\nAvailable Budget: ${game.budget:.2f}")
    print(f"Upgrade Cost: ${const.UPGRADE_COST:.2f}")
    print(f"Maximum Level: {const.LEVELS}")

    buildings = list(game.buildings.keys())

    print(f"\n{'Building':<30} {'Level':<12} {'Efficiency'}")
    print("-" * 60)

    for i, building_name in enumerate(buildings, start=1):
        building = game.buildings[building_name]

        if building.level >= const.EFFICIENCY_THRESHOLD:
            efficiency = "High"
        else:
            efficiency = "Low"

        print(f"[{i}] {building_name:<26}"
              f"{building.level:<12} {efficiency}")

    print("\n[0] Return")

    choice = input("\nSelect a building to upgrade: ").strip()

    if choice == "0":
        return

    if not choice.isdecimal():
        print("Invalid selection")
        return

    choice = int(choice)

    building_name = buildings[choice - 1]

    biulding = game.buildings[building_name]

    # check if upgrade is possible
    if building.level >= const.LEVELS:

        print("\nThis building is already at mazimum level")
        return

    if game.budget <const.UPGRADE_COST:

        print("\nInsufficient funds to upgrade this building")
        return

    #upgrade preview

    print("\n" + "-" *60)
    print("Upgrade Preview".center(60))
    print("-" * 60)

    print(f"Selected Building: {building_name}")
    print(f"Current Level: {building.level}")
    print(F"New Level: {building.level +1}")
    print(f"Upgrade Cost: ${const.UPGRADE_COST:.2f}")

    remaining_budget = game.budget - const.UPGRADE_COST

    print(f"Remaining Budget: ${remaining_budget:.2f}")

    # Including the Bayesian network
    current_probability = dp.predict_high_demand(
        building.level,
        game.campus_event
    )

    upgrade_probability = dp.predict_high_demand(
        building.level + 1,
        game.campus_event
    )

    print("\nBayesian Demand Forcast")

    print(f"Current High Demand Risk:"
            f"{current_probability:.1f}")

    print(f"After Upgrade Risk:"
            f"{upgrade_probability:.1f}")

    if upgrade_probability < current_probability:

        print("This upgrade unlocks high efficiency!")

    elif building.level < const.EFFICIENCY_THRESHOLD:

        levels_needed = (
            const.EFFICIENCY_THRESHOLD - (building.level + 1)
        )
    else:
        print("This building already has high efficiency")

    confirm = input("\nConfirm upgrade? Y/N: ").strip().lower()

    if confirm == "y":

        success = game.buy_upgrades(
            building_name,
            const.UPGRADE_COST
        )

        if success:

            print("\nUpgrade successful!")
            print(f"Building: {building_name}")
            print(f"New Level: {building.level}")
            print(f"Remaining Budget: ${game.budget:.2f}")

        else: 
            print("\nUpgrade failed")

    else:

        print("\nUpgrade cancelled")

def trivia_menu(game):

    print("\n" + "=" * 60)
    print("Sustainability Question".center(60))
    print("=" * 60)

    if game.question_answered:

        print("You have already answered a question this round")
        return
    
    question = game.question_bank.next_question()

    if question is None:

        print("\nYou have campleted all sustainibility questions!")
        return

    print(f"\nTopic: {question['topic']}")

    print("\n" + question["header"])

    print("\n" + question["options"])

    print("[0] Return")

    choice = input("\nEnter your answer: ").strip().lower()

    if choice == "0":
        return

    valid_choices = []

    for option in question["choices"]:
        valid_choices.append(option.lower())

    if choice.lower() not in valid_choices:

        print("\nInvalid answer. Please try again")
        return

    correct, reward = game.question_bank.check(
        question["id"], choice
    )

    game.question_answered = True

    if correct:

        print("\nCORRECT!")

        resource, amount = reward

        game.inventory[resource] += amount
        
        name = resource.replace("_", " ").title()

        print(f"Reward: + {amount}  {name}")
    
    else:
        print("\nINCORRECT!")

    correct_answer = question["choices"][question["answer"]]

    print(f"\nCorrect Answer: {correct_answer}")

    print("\nFeedback:")
    print(question["feedback"])

def advisor_menu(game, allocation):

    while True:

        print("\n" + "=" * 60)
        print("AI Advisor".center(60))
        print("=" * 60)

        event = "Active" if game.campus_event else "Inactive"

        print(f"Campus Event: {event}")
        print(f"Available Budget: ${game.budget:.2f}")
        print(f"Advisor Fee: ${const.ADVISOR_FEE:.2f}")

        print("[1] View Baysetion Demand Forcast")
        print("[2] Reqiest AI Resource Allocation")
        print("[0] Return")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            demand_forecast(game)

        elif choice == "2":
            advisor_allocation(game, allocation)

        elif choice == "0":
            return

        else: 
            print("Invalid selection")

        input("\nPress Enter to continue...")

def demand_forecast(game):

    print("\n" + "=" * 60)
    print("Bayesian Demand Foreact".center(60))
    print("=" * 60)

    event = "Active" if game.campus_event else "Inactive"

    print(f"Campus Event: {event}")

    if game.campus_event:
        print("Warning: Increased campus activity expected")

    print("-" * 60)

    print(
        f"{'Building':<15} "
        f"{'Level':<6} "
        f"{'High Demand':<12} "
        f"{'Expected Units:':<11} "
        f"{'Risk':<10}"
    )

    print("-" * 60)

    for name, building in game.buildings.items():

        probability = dp.predict_high_demand(
            building.level,
            game.campus_event
        )

        expected = dp.predict_demand(
            building.level,
            game.campus_event
        )

        lowest_stock = min(building.stock.values())

        if lowest_stock < const.NORMAL_DEMAND:
            risk = "Critical!"

        elif lowest_stock < const.HIGH_DEMAND:
            risk = "At Risk"

        else:
            risk = "Safe"

        print(
            f"{name:<15} "
            f"{building.level:<6} "
            f"{probability:12.2%} "
            f"{expected:<11.2f} "
            f"{risk:<10}"
        )

    print("-" * 60)

    print("Expected Units = predicted demand per resouce")
    print("Critical = Shortage even under normal demand")
    print("At Risk  = Shortage possible under high demand")
    print("Safe     = Enough stock for either demand level")

def advisor_allocation(game, allocation):

    print("\n" + "=" * 60)
    print("AI Resource Allocation".center(60))
    print("=" * 60)

    if game.budget < const.ADVISOR_FEE:
        print("Insufficient budget for advisor")
        return

    if not any(game.inventory.values()):
        print("Puchase resources before using the advisor")
        return

    buildings = list(game.buildings.keys())

    selected = []

    for i, building in enumerate(buildings, start=1):
        print(f"[{i}] {building}")

    print("\nSelect up to 5 buildings")
    print("Enter 0 when finished")

    while len(selected) < const.MAX_STOPS:

        choice = input("\nSelect a building: ").strip()

        if choice == "0":
            break

        if not choice.isdecimal():
            print("Invalid Selection")
            continue

        choice = int(choice)

        if choice < 1 or choice > len(buildings):
            print("Invalid building")
            continue

        building = buildings[choice - 1]

        if building in selected:
            print("Building already selected")
            continue

        selected.append(building)

        print(f"Added: {building}")
        print(f"Selected: {len(selected)}/{const.MAX_STOPS}")

    if not selected:
        print("No buildings selected")
        return

    print("\nSelected Buildings")
    print("-" * 60)

    for building in selected:
        print(f"- {building}")

    print("-" * 60)
    print(f"Advisor Fee: ${const.ADVISOR_FEE:.2f}")
    print(f"Available Budget: ${game.budget:.2f}")

    if allocation: 
        print("An accepted recommendation replaces your current plan")

    confirm = input(
        "\nRequest AI recommnedation? Y/N: "
    ).strip().lower()

    if confirm != "y":
        print("Advisor cancelled")
        return

    print("\nRunning simulated annealing...")

    original_budget = game.budget

    recommendation = game.askAdvisor(selected)

    if not recommendation:
        game.budget = original_budget
        print("No delivery recommendation available")
        return

    if not game.validate_allocation(recommendation):
        game.budget = original_budget
        print("Delivery unavailable. Advisor fee refunded")
        return

    route = game.calculate_route(list(recommendation.keys()))

    if route is None or route[2] > game.budget:
        game.budget = original_budget
        print("Delivery unavailable. Advisor fee refunded")
        return

    print("\n" + "=" * 60)
    print("AI recommended allocation".center(60))
    print("=" * 60)

    view_allocation(game, recommendation)

    print(f"\nRemaining Budget: ${game.budget:.2f}")

    accept = input(
        "\nUser this delivery plan? Y/N: "
    ).strip().lower()

    if accept == "y":
        allocation.clear()
        allocation.update(recommendation)

        print("\nAI delivery plan accepted")
        print("Advance round to execute deliveries")

    else:
        print("\nRecommendation declines")
        print("Previous delivery plan retained")



def simulator():

    while True:

        print("\n" + "=" * 60)
        print("MONTE CARLO SIMULATION".center(60))
        print("=" * 60)

        print("Compare two resource allocation strategies:")
        print()
        print("Equal Allocation")
        print("Distributes resources evenly across buildings.")
        print()
        print("AI Allocation")
        print("Uses Bayesian predictions and simulated annealing.")

        print("-" * 60)

        print("[1] Quick Simulation (10 games per strategy)")
        print("[2] Full Simulation (200 games per strategy)")
        print("[0] Return to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            num_runs = 10

        elif choice == "2":
            num_runs = 200

        elif choice == "0":
            return

        else:
            print("Invalid selection.")
            continue

        print("\n" + "=" * 60)
        print("RUNNING SIMULATIONS".center(60))
        print("=" * 60)

        print(f"Games per strategy: {num_runs}")
        print(f"Total games: {num_runs * 2}")
        print(f"Random seeds: 1 - {num_runs}")
        print("\nPlease wait...\n")

        equal_results, ai_results = simulation.run_simulations(
            num_runs
        )

        simulation.display_results(
            equal_results,
            ai_results
        )

        if num_runs == 200:

            simulation.save_results(
                equal_results,
                ai_results
            )

        input("\nPress Enter to continue...")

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
            learning.run_learning_mode(gamePlay) 

        elif choice == "5":
            print("\nThank for playing! ")
            break 

        else: 
            print("\nInvalid choice. Please enter 1-5")

if __name__ == "__main__":
    main()