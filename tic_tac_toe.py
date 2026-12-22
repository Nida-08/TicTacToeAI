
# ==========================================
# TIC-TAC-TOE GAME: HUMAN VS COMPUTER
# AI Algorithm: Minimax
# ==========================================

# Create an empty 3x3 game board
board = [" " for _ in range(9)]

# All possible winning combinations
winning_combinations = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
]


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


# Check whether a player has won
def check_winner(player):
    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] == player:
            return True

    return False


# Check whether the game is a draw
def check_draw():
    return " " not in board


# Minimax AI algorithm
def minimax(is_maximizing):
    if check_winner("O"):
        return 1

    if check_winner("X"):
        return -1

    if check_draw():
        return 0

    if is_maximizing:
        best_score = float("-inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(score, best_score)

        return best_score


# Computer chooses the best move
def computer_move():
    best_score = float("-inf")
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    if best_move is not None:
        board[best_move] = "O"

    print("Computer has made its move!")


# Main game function
def play_game():
    print("================================")
    print("      TIC-TAC-TOE GAME")
    print("       Human vs Computer")
    print("================================")
    print("You are X and the computer is O.")

    print("\nBoard positions:")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")

    while True:
        display_board()

        # Human's turn
        human_move()

        if check_winner("X"):
            display_board()
            print("Congratulations! You win!")
            break

        if check_draw():
            display_board()
            print("The game is a draw!")
            break

        # Computer's turn
        computer_move()

        if check_winner("O"):
            display_board()
            print("Computer wins! Better luck next time.")
            break

        if check_draw():
            display_board()
            print("The game is a draw!")
            break


# Start the game
if __name__ == "__main__":
    play_game()
