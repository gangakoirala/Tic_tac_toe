import random

# Print the board
def print_board(board):
    print()
    for i in range(3):
        print(" " + " | ".join(board[i*3:(i+1)*3]))
        if i < 2:
            print("---+---+---")
    print()

# Check if a player has won
def check_winner(board, player):
    wins = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for combo in wins:
        if all(board[pos] == player for pos in combo):
            return True
    return False

# Simple computer move (random choice)
def computer_move(board):
    open_spots = [i for i, spot in enumerate(board) if spot == " "]
    return random.choice(open_spots)

# Save result to a file
def save_result(result):
    with open("results.txt", "a") as f:
        f.write(result + "\n")

# Main game loop
def play_game():
    board = [" "] * 9
    turn = "X"  # player starts

    while True:
        print_board(board)

        if turn == "X":
            # Player move
            try:
                spot = int(input("Pick a spot (1-9): ")) - 1
                if spot not in range(9) or board[spot] != " ":
                    print("That spot is taken or invalid.")
                    continue
            except:
                print("Enter a number 1-9.")
                continue
        else:
            # Computer move
            print("Computer is choosing...")
            spot = computer_move(board)

        board[spot] = turn

        # Check winner
        if check_winner(board, turn):
            print_board(board)
            print(turn + " wins!")
            save_result("Winner: " + turn)
            break

        # Check tie
        if " " not in board:
            print_board(board)
            print("It's a tie!")
            save_result("Tie")
            break

        # Switch turns
        turn = "O" if turn == "X" else "X"

# Menu
def main():
    while True:
        print("=== TIC TAC TOE ===")
        print("1. Play Game")
        print("2. View Results")
        print("3. Quit")

        choice = input("Pick an option: ")

        if choice == "1":
            play_game()
        elif choice == "2":
            try:
                with open("results.txt", "r") as f:
                    print("\n--- Past Results ---")
                    print(f.read())
            except FileNotFoundError:
                print("No results yet.\n")
        elif choice == "3":
            print("Bye,See You Again Soon!")
            break
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()