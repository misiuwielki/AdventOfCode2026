def get_list():
    with open("./list.txt") as f:
        return f.read()

def main():
    text = get_list()
    nums = text.split()
    return_dir : dict[str, int] = {}
    for num in nums:
        if num not in return_dir:
            return_dir[num] = 0
        return_dir[num] += 1
    result = sorted(return_dir.items(), key=lambda item: item[1])[:5]
    print(result)

main()