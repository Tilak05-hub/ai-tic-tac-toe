def check_winner(board, player):
    winning_positions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],

        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],

        [0, 4, 8],
        [2, 4, 6]
    ]

    for position in winning_positions:
        if (
            board[position[0]] == player and
            board[position[1]] == player and
            board[position[2]] == player
        ):
            return True

    return False


def check_draw(board):
    return " " not in board


def get_available_moves(board):
    moves = []

    for index in range(len(board)):
        if board[index] == " ":
            moves.append(index)

    return moves