def get_input():
    with open("./input.txt") as f:
        return f.read()

def count_steps(start: str, dest: str) -> int:
    lst = ["r", "o", "y", "g", "b", "v"]
    match start:
        case "r":
            if dest == "r":
                return 6
            else:
                return lst.index(dest)
        case "o":
            idx = lst.index(dest)
            if idx >= 2:
                return idx - 1
            else:
                return idx + 5
        case "y":
            idx = lst.index(dest)
            if idx >= 3:
                return idx - 2
            else:
                return idx + 4
        case "g":
            idx = lst.index(dest)
            if idx >= 4:
                return idx - 3
            else:
                return idx + 3
        case "b":
            if dest == "v":
                return 1
            else:
                return lst.index(dest) + 2
        case "v":
            idx = lst.index(dest)
            return idx + 1
        case _:
            return 0

def main():
    input = get_input()
    start = "r"
    steps = 0
    for dest in input:
        steps += count_steps(start, dest)
        start = dest
    print(steps)

main()
