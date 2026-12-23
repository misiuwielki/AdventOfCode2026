from matrix import get_input, convert_to_binary, convert_to_integrals, convert_to_matrix, count_squares, count_squares_advanced

def test():
    input_string = get_input("./input.txt")
    binary_string = convert_to_binary(input_string)
    with open("./result.txt", "w") as f:
            f.write(binary_string)
    matrix = convert_to_integrals(binary_string)
    mx = convert_to_matrix(matrix)
    sq = count_squares(mx)
    print(f"grid squares {sq}")
    tsq = count_squares_advanced(mx)
    print(f"with tilted squares {tsq}")


test()