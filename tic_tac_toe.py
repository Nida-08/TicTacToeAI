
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
