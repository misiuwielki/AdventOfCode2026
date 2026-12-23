from typing import TypedDict

class DirDict(TypedDict):
    typ: str
    relatives: list[str]

def get_input(route: str) -> list[str]:
    with open(route) as f:
        return f.read().split("\n")

def dictionarize(directions: list[str]) -> dict[str, DirDict]:
    result: dict[str, DirDict] = {}
    for entry in directions:
        split1 = entry.split(" is ")
        point = split1[0]
        if result.get(point):
            point +="2"
        match split1[1]:
            case s if "at" in s:
                split2 = split1[1].split()
                result[point] = {"typ": "location", "relatives": [split2[-1]]}
            case s if "from" in s:
                split2 = split1[1].split(" from ")
                result[point] = {"typ": "direction", "relatives": split2}
            case s if "between" in s:
                points = split1[1].lstrip(" between")
                split2 = points.split(" and ")
                result[point] = {"typ": "between", "relatives": split2}
            case _:
                pass
    return result

def build_chain(dic: dict[str, DirDict]) -> dict[str, tuple[int, int]]:
    output = "QJWK"
    results: dict[str, tuple[int, int]] = {}
    something = chain_recursion(output, dic, results)
    print(something[output])
    return something

def chain_recursion(key: str, dic: dict[str, DirDict], results: dict[str, tuple[int, int]]) -> dict[str, tuple[int, int]]:
    entry = dic.get(key)
    if entry == None:
        print(results)
        return results
    match entry["typ"]:
        case "location":
            coords = entry["relatives"][0].split(",")
            results[key] = (int(coords[0]), int(coords[1]))
            return results
        case "direction":
            link = entry["relatives"][1]
            print(key, link)
            up_results = chain_recursion(link, dic, results)
            coords = entry["relatives"][0].split(",")
            link_coord = up_results[link]
            key_coords = transform_coordinates(coords, link_coord)
            up_results[key] = key_coords
            return up_results
        case "between":
            a = entry["relatives"][0]
            b = entry["relatives"][1]
            a_result = chain_recursion(a, dic, results)
            b_result = chain_recursion(b, dic, a_result)
            a_coords = b_result[a]
            b_coords = b_result[b]
            c_x = int((a_coords[0] + b_coords[0])/2)
            c_y = int((a_coords[1] + b_coords[1])/2)
            b_result[key] = (c_x, c_y)
            return b_result
        case _:
            return results
            

def transform_coordinates(mods: list[str], coords: tuple[int, int]) -> tuple[int, int]:
    if len(mods) != 2 or len(coords) != 2:
        raise Exception(mods, coords)
    if coords == (0, 0):
        raise Exception("coords unknown")
    result: list[int] = []
    for i in range(len(coords)):
        sign = mods[i][0]
        num = int(mods[i][1:])
        match sign:
            case "+":
                result.append(coords[i] + num)
            case "-":
                result.append(coords[i] - num)
            case _:
                raise Exception("invalid sign: ", sign)
    return (result[0], result[1])
    
