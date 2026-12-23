from main import get_input, count_steps

def counter(input: str):
    lst = ["r", "o", "y", "g", "b", "v"]
    dic: dict[str, int] = {}
    for dest in lst:
        dic[dest] = 0
    for dest in input:
        dic[dest] += 1
    print(dic)
    for key in dic.keys():
        if dic[key] == 0:
            lst.pop(lst.index(key))
    print(lst)
    idx = 0
    steps = 0
    route = ""
    start = "r"
    for _ in range(len(input)):
        start = lst[idx]
        idx = lst.index(start)
        if dic[start] > 0:
            dest = start
        else:
            if start == "o":
                break
            else:
                dest = lst[idx - 1]
                lst.pop(idx)
                idx = -1
        step = count_steps(start, dest)
        steps += step
        route += dest
        #print(f"moving from {start} to {dest} counts as {step}, total steps: {steps}")
        dic[dest] -= 1  
    with open("./route.txt", "w") as f:
        f.write(route)
    print(steps)
    
def main():
    input = get_input()
    counter(input)
main()
