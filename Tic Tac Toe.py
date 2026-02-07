import random

# Function to check if theres a winner
def check_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] != " ":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] != " ":
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return board[0][2]
    return None

# a function for displaing the board on the screen
def print_board(board):
    for i in range(3):
        print("|".join(board[i]))
    print()

# creating a board
board = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]

# playing while theres no winner and also empty squares
while not check_winner(board) and any(" " in row for row in board):
    # players turn
    print_board(board)
    row = int(input("enter a row number between (1 and 3): ")) - 1
    col = int(input("enter a column number between (1 and 3): ")) - 1
    while board[row][col] != " ":
        print("Эта клетка уже занята!")
        row = int(input("enter a row number between (1 and 3): ")) - 1
        col = int(input("enter a column number between (1 and 3): ")) - 1
    board[row][col] = "X"

    # computer turn
    if not check_winner(board) and any(" " in row for row in board):
        print_board(board)
        print("P2 turn:")
        row = random.randint(0, 2)
        col = random.randint(0, 2)
        while board[row][col] != " ":
            row = random.randint(0, 2)
            col = random.randint(0, 2)
        board[row][col] = "O"

# displaying the result of the game
print_board(board)
winner = check_winner(board)
if winner:
    print(f"Winner {winner}!")
else:
    print("Draw!")

