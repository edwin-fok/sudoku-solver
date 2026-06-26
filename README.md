# sudoku-solver
A recursive backtracking algorithm in Python that solves any valid 9x9 Sudoku puzzle. 

The algorithm finds the first empty square on the Sudoku board and attempts to place the digits 1-9 one at a time. Subsequently, the algorithm checks to see whether any Sudoku rules are violated. If no rules are broken, the algorithm attempts to recursive solve the rest of the Sudoku board. If the algorithm hits a dead end, it will reset the most recently edited square to 0 and tries the next digit. This process continues until the board is solved, or all possibilities are exhausted, which means the board is unsolveable. 

A board will be of the form list[list[int]], with an example below:

<img width="246" height="199" alt="image" src="https://github.com/user-attachments/assets/8964740b-679f-4899-9544-ce85d449edd3" />

This board will be presented in a visually appealing format:

<img width="186" height="179" alt="image" src="https://github.com/user-attachments/assets/9382cdb3-46f3-4587-b6fc-93f7c62d32ec" />

