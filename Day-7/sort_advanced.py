from dataclasses import dataclass

@dataclass(frozen=True)
class TwoPoint:
    start: str
    dx: int
    dy: int
    connector: str

@dataclass(frozen=True)
class TriPoint:
    mid: str
    sides: frozenset[str]

@dataclass(frozen=True)
class Alias:
    name: str
    aliases: list[str]

@dataclass(frozen=True)
class Coordinate:
    name: str
    x: int
    y: int

def dictionarize_advanced(directions: list[str]):
    pointers: dict[str, list[TwoPoint | TriPoint | Coordinate]] = {}
    for entry in directions:
        split1 = entry.split(" is ")
        point = split1[0]
        match split1[1]:
                case s if "at" in s:
                    split2 = split1[1].split()
                    split3 = split2[-1].split(",")
                    result = Coordinate(name=point, x=int(split3[0]), y=int(split3[1]))
                    if not pointers.get(point):
                        pointers[point] = []
                    pointers[point].append(result)
                case s if "from" in s:
                    split2 = split1[1].split(" from ")
                    dx, dy = convert_coordinates(split2[0])
                    connector = split2[1]
                    result2 = TwoPoint(start=point, dx=dx, dy=dy, connector=connector)
                    if not pointers.get(point):
                        pointers[point] = []
                    if not pointers.get(connector):
                        pointers[connector] = []
                    pointers[point].append(result2)
                    pointers[connector].append(result2)
                case s if "between" in s:
                    points = split1[1].lstrip(" between")
                    split2 = points.split(" and ")
                    a = split2[0]
                    b = split2[1]
                    sides = frozenset(split2)
                    result3 = TriPoint(mid=point, sides=sides)
                    if not pointers.get(point):
                        pointers[point] = []
                    if not pointers.get(a):
                        pointers[a] = []
                    if not pointers.get(b):
                        pointers[b] = []
                    pointers[point].append(result3)
                    pointers[a].append(result3)
                    pointers[b].append(result3)
                case _:
                    pass

    return pointers

def advanced_recursion(key: str,
                       pointers: dict[str, list[TwoPoint | TriPoint | Coordinate]],
                       results: dict[str, Coordinate]) -> dict[str, Coordinate]:
    waypoints = pointers[key]
    if len(waypoints) == 1:
        results[key] = Coordinate(key, 0, 0)
        return results
    for waypoint in waypoints:
        match waypoint:
            case Coordinate(name=point, x=x, y=y):
                results[point] = Coordinate(point, x, y)
                return results
            case TwoPoint(start=a, dx=dx, dy=dy, connector=b):
                if key == a:
                    up_results = advanced_recursion(b, pointers, results)
                    if up_results[b].x == 0 and up_results[b].y == 0 and not up_results.get(a):
                        up_results[a] = Coordinate(a, 0, 0)
                    else:
                        up_results[a] = Coordinate(a, up_results[b].x + dx, up_results[b].y + dy)
                    return up_results
                else:
                    up_results = advanced_recursion(a, pointers, results)
                    if up_results[a].x == 0 and up_results[a].y == 0 and not up_results.get(b):
                        up_results[b] = Coordinate(b, 0, 0)
                    else:
                        up_results[b] = Coordinate(b, up_results[a].x + dx, up_results[a].y + dy)
                    return up_results
            case TriPoint(mid=mid, sides=sides):
                a, b = sides
                if key == mid:
                    up_results1 = advanced_recursion(a, pointers, results)
                    up_results2 = advanced_recursion(b, pointers, up_results1)
                    if up_results2[b].x == 0 and up_results2[b].y == 0 and not up_results2.get(mid):
                        up_results2[mid] = Coordinate(mid, 0, 0)
                    elif up_results2[a].x == 0 and up_results2[a].y == 0 and not up_results2.get(mid):
                        up_results2[mid] = Coordinate(mid, 0, 0)
                    else:
                        ac = up_results2[a]
                        bc = up_results2[b]
                        up_results2[mid] = Coordinate(mid, int(((ac.x + bc.x)/2)), int(((ac.y + bc.y)/2)))
                if key == 
                    


                    

def convert_coordinates(coo: str) -> tuple[int, int]:
    xy = coo.split(",")
    return int(xy[0]), int(xy[1])