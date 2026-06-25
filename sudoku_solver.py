tester_board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]


def display_board(board: list[list[int]]):
    """
    Displays a Sudoku board in a visually appealing format.
    """
    for i, row in enumerate(board):
        nums = []
        if i in (0, 3, 6):
            print(" ------- ------- ------- ")

        for num in row:
            if num == 0:
                nums.append(" ")
            else:
                nums.append(num)

        col_one, col_two, col_three = "| ", "| ", "| "
        for j, num in enumerate(nums):
            if j in (0, 1, 2):
                col_one += f"{num} "
            elif j in (3, 4, 5):
                col_two += f"{num} "
            elif j in (6, 7, 8):
                col_three += f"{num} "
        line = col_one + col_two + col_three + "|"
        print(line)

    print(" ------- ------- ------- ")


def find_empty_square(board: list[list[int]]) -> tuple[int, int] | None:
    """
    Attempts to find the position of an empty square of a Sudoku board.

    Returns a tuple with the row number and column number of the first empty
    square, and None if there are no empty squares.
    """
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == 0:
                return (i, j)


def is_valid(board: list[list[int]], new_num: int, pos: tuple[int, int]) -> bool:
    """
    Determines whether it is valid to insert a number into a specific position
    on a Sudoku board.

    Returns True if it is valid, and False if it is not valid.

    Parameters:
        board: The current Sudoku board state
        new_num: The number that wishes to be inserted into the board
        pos: The position of where the new_num wishes to be inserted
    """
    row = pos[0]
    col = pos[1]

    # Check if num exists in the row
    for num in board[row]:
        if num == new_num:
            return False

    # Check if num exists in the column
    for i in range(len(board)):
        if board[i][col] == new_num:
            return False

    # Check num is not in the 3x3 box
    box_row = row // 3
    box_col = col // 3

    for j in range(box_row * 3, box_row + 3):
        for k in range(box_col * 3, box_col * 3 + 3):
            if board[j][k] == new_num:
                return False

    return True


def solve_board(board: list[list[int]]) -> bool:
    """
    Attempts to solve a given sudoku board using recursive backtracking.

    If the board is solved, the completed board is printed and this function 
    returns True. 

    If the board is not solved, this function returns False.
    """
    empty_position = find_empty_square(board)

    # Check if there are anymore empty positions
    if not empty_position:
        display_board(board)
        return True
    else:
        row, col = empty_position

    for num in range(1, 10):
        if is_valid(board, num, empty_position):
            board[row][col] = num

            if solve_board(board):
                return True

            # Reset the position that was modified
            board[row][col] = 0

    return False


def convert_board(file: str) -> list[list[int]]:
    """
    Converts a sudoku board in a text file format to the list[list[int]] format.
    """
    with open(file, 'r') as file:
        lines = file.readlines()
        board = []

        # Check if there are 9 rows
        if len(lines) != 9:
            return None

        for line in lines:
            row = []
            for num in line.split():
                # Check if all numbers are digits and there are 9 columns
                if not 0 <= int(num) <= 9 or len(line.split()) != 9:
                    return None

                row.append(int(num))

            board.append(row)

    return board


def main():
    """
    Conducts the main functionality of the Sudoku solver.
    """
    while True:
        input_board = input("Enter the file path of your board: ")

        # Check if the file path exists
        try:
            board = convert_board(input_board)

            # Check if board is 9x9 and all numbers are digits.
            if not board:
                print("The board you wish to solve is invalid.")
                continue
            else:
                break
        except FileNotFoundError:
            print("File not found. Please input a valid file path.")

    solve_board(board)


if __name__ == "__main__":
    main()
