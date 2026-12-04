def create_board():
    spaces = [
        ["", "", ""],
        ["", "", ""],
        ["", "", ""]
    ]
    return spaces
board = create_board()
def display_board(board):
    for row_index, row in enumerate(board):
        for column_index, value in enumerate(row):
            print(value.center(2), end=" ")
            if column_index == 0 or column_index == 1:
                print("|", end= " ")
        print()
        if row_index == 0 or row_index == 1:
            print("---+----+---")

def check_move(board, position):
    if position < 1 or position > 9:
        return False
    row = (position - 1) // 3
    col = (position - 1) % 3
    if board[row][col] == "":
        return True
    return False

def make_move(board, position, value):
    row = (position - 1) // 3
    col = (position - 1) % 3
    if check_move(board, position):
        board[row][col] = value
        return True
    return False

def check_winner(board, value):
    if value != "":
        if value != "" and board[0][0] == board[0][1] == board[0][2] == value:
            print("You Win!")
            return True
        if value != "" and board[1][0] == board[1][1] == board[1][2] == value:
            print("You Win!")
            return True
        if value != "" and board[2][0] == board[2][1] == board[2][2] == value:
            print("You Win!")
            return True
        if value != "" and board[0][0] == board[1][0] == board[2][0] == value:
            print("You Win!")
            return True
        if value != "" and board[0][1] == board[1][1] == board[2][1] == value:
            print("You Win!")
            return True
        if value != "" and board[0][2] == board[1][2] == board[2][2] == value:
            print("You Win!")
            return True
        if value != "" and board[0][0] == board[1][1] == board[2][2] == value:
            print("You Win!")
            return True
        if value != "" and board[0][2] == board[1][1] == board[2][0] == value:
            print("You Win!")
            return True
    return False

def check_draw(board):
    pass