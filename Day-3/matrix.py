import numpy as np
from numpy.typing import NDArray

def get_input(route: str) -> str:
    with open(route) as f:
            return f.read()

def convert_to_binary(matrix_string: str) -> str:
    result = matrix_string.replace(".", "0")
    result = result.replace("#", "1")
    return result

def convert_to_integrals(matrix_string: str) -> list[list[int]]:
    rows = matrix_string.split("\n")
    matrix: list[list[int]] = []
    for row in rows:
        if row == "":
            continue        
        row = row.strip("\n").strip()
        new_row: list[int] = []
        elements = list(row)
        for element in elements:
            if element == "0":
                element = 0
            else:
                element = 1
            new_row.append(element)
        matrix.append(new_row)
    return matrix

def check_matrix(matrix: list[list[int]]):
    row_no = len(matrix)
    row_length = 0
    error = False
    for i in range(len(matrix)):
        row_length = len(matrix[i])
        if row_length != row_no:
            error = True
            print(f"Error on row{i + 1}, row length {row_length} is not equal to {row_no}")
            break
    if not error:
        print("Matrix valid")

def convert_to_matrix(matrix_list: list[list[int]]) -> NDArray[np.int_]:
    mx = np.array(matrix_list, dtype=np.int64)
    return mx

def count_squares(mx: NDArray[np.int_]) -> int:
    n_rows, n_cols = mx.shape
    total = 0

    for x in range(1, n_rows):
        top_left = mx[: n_rows - x, :n_cols - x]
        top_right = mx[:n_rows - x, x:]
        bot_left = mx[x:, :n_cols - x]
        bot_right = mx[x:, x:]

        squares = top_left * top_right * bot_left * bot_right
        total += int(squares.sum())

    return total

def count_squares_advanced(mx: NDArray[np.int_]) -> int:
    n_rows, n_cols = mx.shape
    total = 0
    
    for x in range(-n_rows +1, n_rows):
        for y in range(-n_cols + 1, n_cols):
            if x == 0 and y == 0:
                continue

            x_min = max(0, -x, y-x, y)
            x_max = min(n_rows, n_rows - x, n_rows + y - x, n_rows + y)

            y_min = max(0, -x, -x-y, -y)
            y_max = min(n_cols, n_cols - y, n_cols - x - y, n_cols - x)

            if x_min >= x_max or y_min >= y_max:
                continue

            top_left = mx[x_min:x_max, y_min:y_max]
            top_right = mx[x_min + x:x_max + x, y_min + y:y_max + y]
            bot_left = mx[x_min + x - y:x_max + x - y, y_min + x + y:y_max + x + y]
            bot_right = mx[x_min - y:x_max - y, y_min + x:y_max + x]

            squares = top_left * top_right * bot_left * bot_right
            total += int(squares.sum())
    return total // 4


            
    