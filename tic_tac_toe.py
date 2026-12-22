
# Tic-Tac-Toe Game: Human vs Computer

# Create an empty 3x3 game board
board = [" " for _ in range(9)]


# Display the game board
def display_board():
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")


# Check whether a move is valid
def is_valid_move(position):
    return 0 <= position < 9 and board[position] == " "


# Get the human player's move
def human_move():
    while True:
        try:
            position = int(input("Enter your move (1-9): ")) - 1

            if is_valid_move(position):
                board[position] = "X"
                break
            else:
                print("Invalid move! Choose an empty position.")

        except ValueError:
            print("Please enter a valid number.")
