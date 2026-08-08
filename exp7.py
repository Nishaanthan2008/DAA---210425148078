def is_safe(board, row, col):
    for previous_row in range(row):
        previous_col = board[previous_row]

        # Same column
        if previous_col == col:
            return False

        # Same diagonal
        if abs(previous_row - row) == abs(previous_col - col):
            return False

    return True


def solve_n_queens(n):
    board = [-1] * n
    solutions = []
    backtracks = 0

    def backtrack(row):
        nonlocal backtracks

        if row == n:
            solutions.append(board[:])
            return

        for col in range(n):

            if is_safe(board, row, col):
                board[row] = col

                backtrack(row + 1)

                board[row] = -1
                backtracks += 1

    backtrack(0)

    return solutions, backtracks


def display_board(solution, n):
    print("+" + "---+" * n)

    for row in range(n):
        print("|", end="")

        for col in range(n):

            if solution[row] == col:
                print(" Q |", end="")
            else:
                print(" . |", end="")

        print()
        print("+" + "---+" * n)


# Main program

for n in [4, 6, 8]:

    solutions, backtracks = solve_n_queens(n)

    print(f"\nN = {n}")
    print("Number of solutions:", len(solutions))
    print("Backtracks:", backtracks)

    if n == 4:

        print("\nAll solutions for 4-Queens:")

        for i, solution in enumerate(solutions, 1):

            print(f"\nSolution {i}: {solution}")
            display_board(solution, n)