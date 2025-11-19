

def switch_turn(current_turn):
    return "O" if current_turn == "X" else "X"

def play(position, current_turn):
    if game_board[position] == " ":
        game_board[position] = current_turn
        return True
    return False

def check_winner(board):
    winning_comb = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    for comb in winning_comb:
        if board[comb[0]] == board[comb[1]] == board[comb[2]] != " ":
            return board[comb[0]]
    if " " not in board:
        return "Draw"
    return None

def print_board():
    print(f"""
     {game_board[0]} | {game_board[1]} | {game_board[2]} 
    ---+---+---
     {game_board[3]} | {game_board[4]} | {game_board[5]} 
    ---+---+---
     {game_board[6]} | {game_board[7]} | {game_board[8]} 
    """)

def is_board_full(board):
    return " " not in board

if __name__ == "__main__":

    current_turn = "O"
    game_board = [" "] * 9

    while True:
        print_board()
        position = int(input(f"Player {current_turn}, enter your move (0-8): "))
        if position < 0 or position > 8:
            print("Invalid position. Try again.")
            continue
        if not play(position, current_turn):
            print("Position already taken. Try again.")
            continue
        winner = check_winner(game_board)
        if winner:
            print_board()
            if winner == "Draw":
                print("The game is a draw!")
            else:
                print(f"Player {winner} wins!")
            break
        current_turn = switch_turn(current_turn)