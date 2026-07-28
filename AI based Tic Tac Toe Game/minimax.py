from game import check_winner, check_draw, get_available_moves


def minimax(board, depth, is_maximizing):
    
    # AI wins
    if check_winner(board, "O"):
        return 1

    # Player wins
    if check_winner(board, "X"):
        return -1

    # Draw
    if check_draw(board):
        return 0


    if is_maximizing:
        best_score = -float("inf")

        for move in get_available_moves(board):
            board[move] = "O"

            score = minimax(board, depth + 1, False)

            board[move] = " "

            best_score = max(score, best_score)

        return best_score


    else:
        best_score = float("inf")

        for move in get_available_moves(board):
            board[move] = "X"

            score = minimax(board, depth + 1, True)

            board[move] = " "

            best_score = min(score, best_score)

        return best_score



def find_best_move(board):

    best_score = -float("inf")
    best_move = None


    for move in get_available_moves(board):

        board[move] = "O"

        score = minimax(board, 0, False)

        board[move] = " "


        if score > best_score:
            best_score = score
            best_move = move


    return best_move