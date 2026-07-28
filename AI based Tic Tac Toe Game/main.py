from board import create_board, display_board, make_move
from game import check_winner, check_draw
from minimax import find_best_move


def play_game():

    board = create_board()

    print("AI Based Tic Tac Toe")
    print("You are X")
    print("AI is O")

    display_board(board)


    while True:

        # Player move
        while True:
            try:
                position = int(input("Enter your move (1-9): ")) - 1

                if position < 0 or position > 8:
                    print("Enter a number between 1 and 9")
                    continue

                if make_move(board, position, "X"):
                    break

                else:
                    print("Position already occupied")

            except ValueError:
                print("Please enter a valid number")


        display_board(board)


        if check_winner(board, "X"):
            print("Congratulations! You Win 🎉")
            break


        if check_draw(board):
            print("Game Draw!")
            break



        # AI move
        print("AI is thinking...")

        ai_move = find_best_move(board)

        make_move(board, ai_move, "O")


        display_board(board)


        if check_winner(board, "O"):
            print("AI Wins! Better luck next time 🤖")
            break


        if check_draw(board):
            print("Game Draw!")
            break



if __name__ == "__main__":
    play_game()