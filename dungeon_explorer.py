import pickle
import random

SAVE_FILE = "dungeon_save.dat"

def showStartingMenu():
    print("===== DUNGEON EXPLORER =====")
    print("1. New Game")
    print("2. Load Game")
    print("3. Exit")

def showMainMenu(playerName, health, gold, roomsExplored):
    print()
    print("===== MAIN MENU =====")
    print(f"Player: {playerName}")
    print(f"Health: {health}")
    print(f"Gold: {gold}")
    print(f"Rooms Explored: {roomsExplored} / 10")
    print("1. Explore Next Room")
    print("2. View Inventory")
    print("3. Use Healing Potion")
    print("4. Save Game")
    print("5. Quit Game")

def fightMonster(health, gold, roomsExplored):
    monsterRoll = random.randint(1, 3)
    if monsterRoll == 1:
        monsterName = "Goblin"
        monsterHealth = 20
        minDamage = 3
        maxDamage = 8
    elif monsterRoll == 2:
        monsterName = "Skeleton"
        monsterHealth = 30
        minDamage = 5
        maxDamage = 10
    else:
        monsterName = "Orc"
        monsterHealth = 40
        minDamage = 7
        maxDamage = 12

    print(f"A wild {monsterName} appears! (Health: {monsterHealth})")

    while monsterHealth > 0 and health > 0:
        print()
        print(f"Your Health: {health} | {monsterName} Health: {monsterHealth}")
        print("1. Attack")
        print("2. Run Away")
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                playerDamage = random.randint(8, 15)
                monsterHealth -= playerDamage
                if monsterHealth < 0:
                    monsterHealth = 0
                print(f"You attack the {monsterName} for {playerDamage} damage!")

                if monsterHealth == 0:
                    print(f"You defeated the {monsterName}!")
                    gold += 10
                    roomsExplored += 1
                    print("You found 10 gold on the monster!")
                    print(f"Total Gold: {gold}")
                    break

                monsterDamage = random.randint(minDamage, maxDamage)
                health -= monsterDamage
                if health < 0:
                    health = 0
                print(f"The {monsterName} attacks you for {monsterDamage} damage!")

            elif choice == 2:
                escapeRoll = random.randint(1, 2)
                if escapeRoll == 1:
                    print("You successfully escaped!")
                    roomsExplored += 1
                    break
                else:
                    print("You failed to escape!")
                    monsterDamage = random.randint(minDamage, maxDamage)
                    health -= monsterDamage
                    if health < 0:
                        health = 0
                    print(f"The {monsterName} attacks you for {monsterDamage} damage!")
            else:
                print("Invalid choice. Please enter 1 or 2.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    if health == 0:
        print()
        print("====================================")
        print("             GAME OVER              ")
        print("          (╯°□°)╯︵ ┻━┻            ")
        print("====================================")
        print("You were defeated in the dungeon!")
        print(f"Rooms Explored: {roomsExplored}")
        print(f"Total Gold: {gold}")

    return health, gold, roomsExplored


def exploreRoom(health, gold, roomsExplored, inventory):
    print()
    print("You enter the next room...")
    encounter = random.randint(1, 10)

    if encounter <= 4:
        health, gold, roomsExplored = fightMonster(health, gold, roomsExplored)        
        
    elif encounter <= 7:
        foundGold = random.randint(10, 30)
        gold += foundGold
        print("You discovered a treasure chest!")
        print(f"You found {foundGold} gold!")
        print(f"Total Gold: {gold}")
        roomsExplored += 1
        
    elif encounter <= 9:
        inventory.append("Healing Potion")
        print("You discovered a Healing Potion!")              
        print("The potion has been added to your inventory.")
        roomsExplored += 1
        
    else:
        print("You enter a dark, empty room.")
        print("There is nothing here.")
        roomsExplored += 1

    return health, gold, roomsExplored

def viewInventory(inventory):
    print()
    print("===== INVENTORY =====")
    if len(inventory) == 0:
        print("Your inventory is empty.")
    else:
        for i in range(len(inventory)):
            print(f"{i + 1}. {inventory[i]}")

def useHealingPotion(health, inventory):
    print()
    if "Healing Potion" not in inventory:
        print("You do not have any Healing Potions!")
    elif health >= 100:
        print("Your health is already full (100)!")
    else:
        inventory.remove("Healing Potion")
        oldHealth = health
        health += 25
        if health > 100:
            health = 100
        healed = health - oldHealth
        print(f"You drink a Healing Potion and restore {healed} health!")
        print(f"Current Health: {health}")
    return health

def saveGame(playerName, health, gold, roomsExplored, inventory):
    gameData = [playerName, health, gold, roomsExplored, inventory]
    with open(SAVE_FILE, "wb") as file:
        pickle.dump(gameData, file)
    print()
    print("Game saved successfully!")


def loadGame():
    try:
        with open(SAVE_FILE, "rb") as file:
            gameData = pickle.load(file)
        print()
        print("Game loaded successfully!")
        return gameData
    except FileNotFoundError:
        print()
        print("No saved game found.")
        return []

def playGame(playerName, health, gold, roomsExplored, inventory):
    while True:
        if health <= 0:
            break
        
        if roomsExplored >= 10 and health > 0:
            print()
            print("=======================================")
            print("            CONGRATULATIONS!           ")
            print("v('-')v (>'-')> ( ^-^ ) <('-'<) ^('-')^")
            print("=======================================")
            print(f"{playerName} has escaped the dungeon!")
            print(f"Rooms Explored: {roomsExplored}")
            print(f"Remaining Health: {health}")
            print(f"Total Gold: {gold}")
            print("You Win!")
            break
        
        showMainMenu(playerName, health, gold, roomsExplored)
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                health, gold, roomsExplored = exploreRoom(health, gold, roomsExplored, inventory)
                
            elif choice == 2:
                viewInventory(inventory)
                
            elif choice == 3:
                health = useHealingPotion(health, inventory)
                
            elif choice == 4:
                saveGame(playerName, health, gold, roomsExplored, inventory)
                
            elif choice == 5:
                print("Quitting current game...")
                break
            
            else:
                print("Invalid choice. Please enter a number from 1 to 5.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    while True:
        showStartingMenu()
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                print()
                playerName = input("Enter your name: ")
                health = 100
                gold = 0
                roomsExplored = 0
                inventory = []
                print(f"Welcome to Dungeon Explorer, {playerName}!")
                print("You must survive 10 rooms to escape!")
                playGame(playerName, health, gold, roomsExplored, inventory)
                
            elif choice == 2:
                gameData = loadGame()
                if len(gameData) > 0:
                    playerName, health, gold, roomsExplored, inventory = gameData
                    print(f"Welcome back, {playerName}!")
                    playGame(playerName, health, gold, roomsExplored, inventory)
                
            elif choice == 3:
                print("Thanks for playing Dungeon Explorer! Goodbye!")
                break
            
            else:
                print("Invalid choice. Please enter a number from 1 to 3.")
                
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        print()

if __name__ == "__main__":
    main()
