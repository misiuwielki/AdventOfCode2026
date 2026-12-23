def get_input(route: str) -> str:
    with open(route) as f:
        return f.read()

def load_barcodes(input_str: str) -> list[str]:
    return input_str.split("\n")

def load_barcodes2(input_str: str) -> str:
    parts = load_barcodes(input_str)
    return "".join(parts)

def question_comparator(num: int) -> str:
    result = ""
    for _ in range(num):
        result += "?"
    return result

def skip_blank(code: str) -> int:
    comparator = question_comparator(len(code))
    if code == comparator:
        return 1
    else:
        return 0

def count_colors(code: str) -> int:
    lst: list[str] = []
    counter = 0
    elements = list(code)
    for element in elements:
        if element == "?":
            continue
        elif element not in lst:
            lst.append(element)
            counter += 1
    return counter

def trim_questions(code: str) -> str:
    return code.strip("?")

def modulo_test(code: str, min: int) -> int:
    l = len(code)
    for k in range(min, l):
        conflict_flag = False
        for i in range(k):
            color = None
            j = i
            while j < l:
                ch = code[j]
                if ch != "?":
                    if color is None:
                        color = ch
                    elif color != ch:
                        conflict_flag = True
                        break
                j += k
            if conflict_flag:
                break
        if not conflict_flag:
            return k
    return l

        