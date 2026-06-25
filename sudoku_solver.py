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
    Attempts to find the position of an empty square of a Sudoku board that
    contains the least number of options.

    Returns a tuple with the row number and column number of the first empty
    square, and None if there are no empty squares.
    """
    options = {}

    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == 0:
                pos = (i, j)
                num_options = get_options(board, pos)
                options[pos] = num_options

    if not options:
        return None

    return min(options, key=options.get)


def get_options(board: list[list[int]], pos: tuple[int, int]) -> int:
    """
    Returns the number of options available for the specified position.
    """
    taken_nums = get_taken_nums(board, pos)
    digits = [x for x in range(1, 10)]

    return len([y for y in digits if y not in taken_nums])


def get_taken_nums(board: list[list[int]], pos: tuple[int, int]) -> list[int]:
    """
    Returns a list of numbers that are already taken and cannot be used
    at the position specified.
    """
    row = pos[0]
    col = pos[1]
    taken_nums = []

    # Add numbers in the same row
    for num in board[row]:
        if num != 0 and num not in taken_nums:
            taken_nums.append(num)

    # Add numbers in the same column
    for i in range(len(board)):
        num = board[i][col]
        if num != 0 and num not in taken_nums:
            taken_nums.append(num)

    # Calculate the 3x3 box the position is in
    box_row = row // 3
    box_col = col // 3

    # Add numbers in the box the position is in
    for j in range(box_row * 3, box_row * 3 + 3):
        for k in range(box_col * 3, box_col * 3 + 3):
            num = board[j][k]
            if num != 0 and num not in taken_nums:
                taken_nums.append(num)

    return taken_nums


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
    return new_num not in get_taken_nums(board, pos)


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
            raise ValueError("Board must be 9x9 and have only digits")

        for line in lines:
            row = []
            for num in line.split():
                # Check if all numbers are digits and there are 9 columns
                if not 0 <= int(num) <= 9 or len(line.split()) != 9:
                    raise ValueError("Board must be 9x9 and have only digits")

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
        except ValueError as e:
            print(e)

    solve_board(board)


if __name__ == "__main__":
    main()
