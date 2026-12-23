from main import count_steps
from main2 import counter

def get_input():
    with open("./tests.txt") as f:
            return f.read()

def test():
    input = get_input()
    cases = input.split()
    for case in cases:
        start = "r"
        steps = 0
        for dest in case:
            step = count_steps(start, dest)
            steps += step
            start = dest
        print(steps)
def test2():
    input = get_input()
    cases = input.split()
    for i in range(len(cases)):
        counter(cases[i])

test2()