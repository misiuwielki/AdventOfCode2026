import numpy as np
def get_input(route: str) -> list[str]:
    with open(route) as f:
        return f.read().split("\n")

def create_dict(input: str) -> dict[int, set[int]]:
    dic: dict[int, set[int]] = {}
    connections = get_input(input)
    for con in connections:
        main, subs = con.split("-")
        sub_list = subs.split(",")
        if int(main) not in dic.keys():
            dic[int(main)] = set()
        dic[int(main)].update({int(s) for s in sub_list})
        for sub in sub_list:
            if int(sub) not in dic.keys():
                dic[int(sub)] = set()
            dic[int(sub)].add(int(main))
    for key in dic.keys():
        if key in dic[key]:
            dic[key].remove(key)
    return dict(sorted(dic.items(), key=lambda item: len(item[1])))

def divide_points(dic: dict[int, set[int]]) -> tuple[dict[int, set[int]], dict[int, set[int]], dict[int, set[int]]]:
    corners: dict[int, set[int]] = {}
    edges: dict[int, set[int]] = {}
    middle: dict[int, set[int]] = {}
    for key, value in dic.items():
        if len(value) == 2:
            corners[key] = value
        elif len(value) == 3:
            edges[key] = value
        else:
            middle[key] = value
    return corners, edges, middle

def build_matrix(dic: dict[int, set[int]]):
    corners, edges, _ = divide_points(dic)
    mx = np.zeros((41, 41), dtype=np.int_)
    key = next(iter(corners.keys()))
    mx[0, 0] = key
    mx[0, 1] = corners[key].pop()
    mx[1, 0] = corners[key].pop()
    y = 1
    last = mx[0, 1]
    second_last = key
    for y in range(2, 41):
        points = edges[last]
        if y == 40:
            point = next(iter(points & corners.keys()), None)
            if point is not None:
                mx[0, y] = point
            break
        for point in points:
            if point in edges.keys() and point != last and point != second_last:
                mx[0, y] = point
                second_last = last
                last = point
                break
    last = mx[1, 0]
    for x in range(2, 41):
        points = edges[last]
        if x == 40:
            point = next(iter(points & corners.keys()), None)
            if point is not None:
                mx[x, 0] = point
            break
        for point in points:
            if point in edges.keys() and point != last and point != second_last:
                mx[x, 0] = point
                second_last = last
                last = point
                break
    for y in range(1, 41):
        for x in range(1, 41):
            u = mx[x-1, y]
            l = mx[x, y-1]
            ul = mx[x-1, y-1]
            common = dic[u].intersection(dic[l])
            target = common - {ul}
            mx[x, y] = target.pop()
            x += 1
        y += 1

    np.savetxt("matrix.txt", mx, fmt="%d")
    print(mx[20, 20])
    print(np.where(mx == 1))
    print(np.where(mx == 2))
    print(np.where(mx == 3))
    print(np.where(mx == 2026))



            