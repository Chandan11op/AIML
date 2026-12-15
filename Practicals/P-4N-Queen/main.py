def print_board(board, n):

    for i in range(n):
        for j in range(n):
            print("Q" if board[i][j] == 1 else ".", end=" ")
        print()


def is_safe(board, row, col, n):


    for i in range(row):
        if board[i][col] == 1:
            return False


    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1


    i = row - 1
    j = col + 1

    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True

def solve_n_queen(board, row, n):

    if row == n:
        print_board(board, n)
        return True
    
    for col in range(n):

        if is_safe(board, row, col, n):

            board[row][col] = 1

            if solve_n_queen(board, row + 1, n):
                return True

            board[row][col] = 0

    return False

n = 4
board = [[0 for i in range(n)] for j in range(n)]

if solve_n_queen(board, 0, n):
    print("Solution Found!")
else:
    print("No Solution Exists!")