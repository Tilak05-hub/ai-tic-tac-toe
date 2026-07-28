def create_board():
    return [" " for _ in range(9)]


def display_board(board):
    print()
    print("-------------")
    print(f"| {board[0]} | {board[1]} | {board[2]} |")
    print("-------------")
    print(f"| {board[3]} | {board[4]} | {board[5]} |")
    print("-------------")
    print(f"| {board[6]} | {board[7]} | {board[8]} |")
    print("-------------")
    print()


def is_position_empty(board, position):
    return board[position] == " "


def make_move(board, position, player):
    if is_position_empty(board, position):
        board[position] = player
        return True
    
    return False