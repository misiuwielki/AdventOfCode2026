def backspace(_:str):
    def handler(string: str) -> str:
        if len(string) == 1:
            return "0"
        else:
            return string[:-1]
    return handler

def octal(_: str):
    def handler(string: str) ->str:
        num = int(string)
        o = oct(num)
        return o[2:6]
    return handler

def append(num: str):
    def handler(string: str) -> str:
        if string == "0":
            return num
        elif len(string) == 4:
            return string
        else:
            return string + num
    return handler

def multiply(num: str):
    def handler(string: str) -> str:
        base = int(string)
        num_i = int(num)
        result = base * num_i
        if len(str(result)) > 4:
            return string
        else:
            return str(result)
    return handler

def divide( num: str):
    def handler(string: str) -> str:
        base = int(string)
        num_i = int(num)
        result = base // num_i
        return str(result)
    return handler

def convert(num1: str, num2: str):
    def handler(string: str) -> str:
        return string.replace(num1, num2)
    return handler