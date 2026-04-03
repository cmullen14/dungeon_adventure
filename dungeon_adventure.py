import random

def setup_player():
    name = input("Enter your name: ")
    player_profile = {
        "name": name,
        "health": 10,
        "inventory": []
    }
    return player_profile

def create_treasures():
    # TODO: Create a dictionary of treasure names and integer values
    treasures = {
        "gold coin": random.randint(3, 12),
        "ruby": random.randint(3, 12),
        "ancient scroll": random.randint(3, 12),
        "emerald": random.randint(3, 12),
        "silver ring": random.randint(3, 12)
    }
    # TODO: Return the dictionary
    return treasures

def main():
        user_player = setup_player()
        game_treasures = create_treasures()
        print(f"\nWelcome, {user_player['name']}!")
        print(f"Your starting health is {user_player['health']}.")
        print(f"Treasures available in this dungeon: {list(game_treasures.keys())}")
        run_game_loop(user_player, game_treasures)
if __name__ == "__main__":

    def display_options(room_num):
        print(f"\nYou are in room {room_num}")
        print("What would you like to do?")
        print("1. Search for treasure")
        print("2. Move to next room")
        print("3. Check health and inventory")
        print("4. Quit the game")

def search_room(player, treasures):
        # TODO: Randomly assign outcome = random.choice(["treasure", "trap"])
        outcome = random.choice(["treasure", "trap"])
        # TODO: Write an if/else to handle treasure vs trap outcomes
        if outcome == "treasure":
            # Get a list of all treasure names and pick one randomly
            treasure_names = list(treasures.keys())
            found_item = random.choice(treasure_names)
            # TODO: Update player dictionary accordingly
            player["inventory"].append(found_item)
            # TODO: Print messages describing what happened
            print(f"You found a {found_item}! It has been added to your inventory.")

        else:
            player["health"] -= 2
            
            print("It's a trap! You triggered a poison dart and lost 2 health.")

def check_status(player):
        # TODO: Print player health
        print(f"Health: {player['health']}")
        # TODO: If the inventory list is not empty, print items joined by commas
        if player["inventory"]:
            inventory_string = ", ".join(player["inventory"])
            print(f"Inventory: {inventory_string}")
        else:
            print("Inventory: You have no items yet.")

def end_game(player, treasures):
        total_score = 0
        for item in player["inventory"]:
            total_score += treasures.get(item, 0)
    
        print("\n--- FINAL SUMMARY ---")
        print(f"Final Health: {player['health']}")
    
        inventory_list = ", ".join(player["inventory"]) if player["inventory"] else "None"
        print(f"Items Collected: {inventory_list}")
        print(f"Total Treasure Value: {total_score}")
        print("\nGame Over! Thanks for playing the Dungeon Adventure.")

def run_game_loop(player, treasures):
    # TODO: Loop through 5 rooms (1–5)
    for room_num in range(1, 6):
        print(f"\n--- ROOM {room_num} ---")

        # TODO: Inside each room, use a while loop for player actions
        in_room = True
        while in_room:
            # Check if player is still alive before showing options
            if player["health"] < 1:
                print("\nYou have collapsed from your injuries!")
                end_game(player, treasures)
                return  # Exit the entire game loop

            display_options(room_num)
            
            # TODO: Prompt player choice using input()
            choice = input("Select an option (1-4): ")

            # TODO: Use if/elif to handle each choice (1-4)
            if choice == "1":
                search_room(player, treasures)
            elif choice == "2":
                print("Moving on to the next area...")
                in_room = False # Breaks the inner loop to move to the next room
            elif choice == "3":
                check_status(player)
            elif choice == "4":
                # TODO: Break or return appropriately when player quits
                print("You decided to abandon the quest.")
                end_game(player, treasures)
                return # Exit the entire game loop
            else:
                print("Invalid choice, try again.")

    # TODO: Call end_game() after all rooms are explored
    print("\nYou have successfully navigated the entire dungeon!")
    end_game(player, treasures)

    if __name__ == "__main__":
        player = setup_player()
        treasures = create_treasures()
    run_game_loop(player, treasures)

main()