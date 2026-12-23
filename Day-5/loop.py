from controls import backspace, octal, append, multiply, divide, convert
from collections.abc import Callable

def get_input(route: str) -> list[str]:
    with open(route) as f:
        return f.read().split(" ")

def create_buttons(route: str) -> dict[str, Callable[[str], str]]:
    buttons = get_input(route)
    button_dict: dict[str, Callable[[str], str]] = {}
    for button in buttons:
        b_text = button.strip("[]")
        match b_text:
            case "oct":
                button_dict[button] = octal("")
            case "bksp":
                button_dict[button] = backspace("")
            case s if "*" in s:
                button_dict[button] = multiply(b_text[1:])
            case s if "/" in s:
                button_dict[button] = divide(b_text[1:])
            case s if "->" in s:
                button_dict[button] = convert(b_text[0], b_text[-1])
            case s if len(s) == 1:
                button_dict[button] = append(b_text)
            case _:
                pass
    return button_dict

def try_3_times(buttons: dict[str, Callable[[str], str]]) -> set[int]:
    result: set[int] = set()
    for key in buttons.keys():
        one = buttons[key]("0")
        result.add(int(one))
        for key in buttons.keys():
            two = buttons[key](one)
            result.add(int(two))
            for key in buttons.keys():
                three = buttons[key](two)
                result.add(int(three))
    return result

def try_1_time(buttons: dict[str, Callable[[str], str]], input: str) -> list[int]:
    result: list[int] = []
    for key in buttons.keys():
        one = buttons[key](input)
        print(f"input {input}, function {key}, result: {one}")
        result.append(int(one))
    return result

def try_ad_infinitum(buttons: dict[str, Callable[[str], str]]) -> set[int]:
    superset: set[int] = {0}
    tried: set[int] = set()
    queue = superset - tried
    while queue:
        input = queue.pop()
        for key in buttons.keys():
            one = buttons[key](str(input))
            superset.add(int(one))
        tried.add(input)
        queue = superset - tried
    return superset
