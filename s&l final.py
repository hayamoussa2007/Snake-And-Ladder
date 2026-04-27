import random

# Board
board = [
   [100, 99, 98, 97, 96, 95, 94, 93, 92, 91],
   [81, 82, 83, 84, 85, 86, 87, 88, 89, 90],
   [80, 79, 78, 77, 76, 75, 74, 73, 72, 71],
   [61, 62, 63, 64, 65, 66, 67, 68, 69, 70],
   [60, 59, 58, 57, 56, 55, 54, 53, 52, 51],
   [41, 42, 43, 44, 45, 46, 47, 48, 49, 50],
   [40, 39, 38, 37, 36, 35, 34, 33, 32, 31],
   [21, 22, 23, 24, 25, 26, 27, 28, 29, 30],
   [20, 19, 18, 17, 16, 15, 14, 13, 12, 11],
   [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
]

# Snakes and ladders positions
snakes = {
   16: 6,
   47: 26,
   49: 11,
   56: 53,
   62: 19,
   64: 60,
   87: 24,
   93: 73,
   95: 75,
   98: 78,
}

ladders = {
   1: 38,
   4: 14,
   9: 31,
   21: 42,
   28: 84,
   36: 44,
   51: 67,
   71: 91,
   80: 100,
}


def dice():
   return random.randint(1, 6)


def choose_mode():
   while True:
       mode = input("Do you want to play against the computer (1) or multiplayer (2)? Enter 1 or 2: ")
       if mode == "1":
           return "computer"
       elif mode == "2":
           return "multiplayer"
       else:
           print("Invalid choice. Please enter 1 or 2.")


def start(player_names, mode):
   if mode == "computer":
       input(f"{player_names[0]}, press enter to roll the dice")
       p1 = dice()
       print(f"{player_names[0]} rolled a {p1}")
       p2 = random.randint(1, 6)
       print(f"Computer rolled a {p2}")
   else:
       input(f"{player_names[0]}, press enter to roll the dice")
       p1 = dice()
       print(f"{player_names[0]} rolled a {p1}")
       input(f"{player_names[1]}, press enter to roll the dice")
       p2 = dice()
       print(f"{player_names[1]} rolled a {p2}")

   if p2 > p1:
       player_names[0], player_names[1] = player_names[1], player_names[0]
       print(f"{player_names[0]} goes first!")
   else:
       print(f"{player_names[0]} goes first!")
   return player_names


def move_object(position, dice_roll):
   new_position = position + dice_roll
   if new_position > 100:
       print(f"You rolled {dice_roll}, but stay at {position} (the limit is 100)")
       return position

   print(f"You rolled {dice_roll} and moved from {position} to {new_position}")

   if new_position in snakes:
       print(f"Snake slides you down from {new_position} to {snakes[new_position]}")
       return snakes[new_position]
   elif new_position in ladders:
       print(f"Ladder takes you up from {new_position} to {ladders[new_position]}")
       return ladders[new_position]

   return new_position


def print_board(positions, player_names):
   print("\nCurrent board:")
   for idx, row in enumerate(board): #breaks down 2D lists into 1D lists
       for cell in row: #checks if the cell is occupied by any player
           if cell in positions:
               player_index = positions.index(cell)
               print(f"[{player_names[player_index]}]", end=" ")
           else:
               print(f"{cell:3}", end=" ")
       print()


def pause_game(player_names, positions):
   while True:
       choice = input("Game paused. Enter 'c' to continue or 'e' to end the game: ").strip().lower()
       if choice == 'c':
           print("Resuming game...")
           return False
       elif choice == 'e':
           save_data(player_names, positions)
           print("Exiting the game. Goodbye!")
           return True
       else:
           print("Invalid choice. Please enter 'c' to continue or 'e' to end.")


def save_data(player_names, positions):
   save_choice = input("Do you want to save the game before exiting? (yes/no): ").strip().lower()
   if save_choice == 'yes':
       file_name = f"{player_names[0]} and {player_names[1]}.txt"
       with open(file_name, "w") as file:
           file.write(f"{positions[0]}\n")
           file.write(f"{positions[1]}\n")
       print(f"Game saved to {file_name}.")
   else:
       print("Game not saved.")


def check_game():
   print("Welcome to Snakes and Ladders!")
   player_names = []

   for i in range(1, 3):
       name = input(f"Enter name for player {i}: ")
       player_names.append(name)

   file_name = f"{player_names[0]} and {player_names[1]}.txt"
   try:
       with open(file_name, "r") as file: #The 'with' statement ensures the file gets closed after using it to avoid the loss of important data
           choice = input("A previous game was found. Do you want to resume it? (y/n): ").strip().lower()
           if choice == 'y':
               positions = [int(file.readline().strip()), int(file.readline().strip())]
               print("Resuming game...")
               print_board(positions, player_names)
               return player_names, positions
   except FileNotFoundError:
       print("No previous game found. Starting a new game.")

   return player_names, [0, 0]


def game():
   mode = choose_mode()
   player_names, positions = check_game()

   if mode == "computer" and "Computer" not in player_names:
       player_names[1] = "Computer"

   print("First lets see who goes first")

   start(player_names, mode)

   print("game starts!")

   while max(positions) < 100:
       for current_player in range(2):
           print_board(positions, player_names)

           if mode == "computer" and player_names[current_player] == "Computer":
               dice_roll = dice()
               print(f"Computer is thinking...")
               input("Press enter to see what happens.")
               print(f"Computer rolled a {dice_roll}")
           else:
               input(f"{player_names[current_player]}, press enter to roll the dice")
               dice_roll = dice()

           new_position = move_object(positions[current_player], dice_roll)

           if new_position in positions: #checks if the new position is occupied by another player
               occupied_player_index = positions.index(new_position)
               print(
                   f"{player_names[current_player]} landed on {new_position}, but it's occupied by {player_names[occupied_player_index]}!")
               print(f"{player_names[occupied_player_index]} is knocked back to the starting square.")
               positions[occupied_player_index] = 0

           positions[current_player] = new_position

           if new_position == 100:
               print(f"Congratulations {player_names[current_player]}! You've reached 100 and won the game!")
               return

           pause_choice = input("Type 'p' to pause or press Enter to continue: ").strip().lower()
           if pause_choice == 'p':
               if pause_game(player_names, positions):
                   return

   print("Game over!")


print("Game rules: ")
print("1. Decide who goes first by rolling the dice. The player who rolls the highest number goes first.")
print("2. On the player's turn, a player rolls the dice and moves forward the number of spaces shown on the dice.")
print("3. If a player lands on a square with a ladder, they move up to the top of the ladder.")
print("4. If a player lands on a square with a snake at the head, they slide down to the bottom of the snake.")
print("5. If a player lands on a square that is already occupied by another player, the other player is knocked back to the starting square.")
print("6. The first player to reach the 100th square wins the game.")
print("7. If a player rolls a number that would take them beyond the 100th square, they remain where they are.")

game() 
 
