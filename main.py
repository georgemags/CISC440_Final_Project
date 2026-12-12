GAME_MODE = None # Undecided gamemode at the start of the program.
choices = ["yes", "no"]
print("Hello, aspiring Resource Manager!")
print("Before we begin, do you wish to play the game yourself?")
while True:
    choice = input("Enter 'yes' if you want to play the game yourself or 'no' if you want the program to run in Simulation Mode.").strip().lower()
    if choice in choices:
        break
    print("Please enter 'yes' or 'no'. Try again.")
    
if (choice == "yes"):
    print("Welcome, Resource Manager!")
    GAME_MODE = True
else:
    print("Simulation Mode Entered.")
    GAME_MODE = False
    

# The player plays the game; will alter what's in game.py.
def gamePlay():
    pass

# Simulation mode; alters settings for the game.
def simulator():
    pass