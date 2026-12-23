from dictionary import create_dict, build_matrix

def main():
    dic = create_dict("./input.txt")
    with open("./result.txt", "w") as f:
        for key, value in dic.items():
            f.write(f"{key}: {value}\n")
    build_matrix(dic)

main()