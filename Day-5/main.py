from loop import create_buttons, try_3_times, try_ad_infinitum

def main():
    dic = create_buttons("./input.txt")
    result = try_ad_infinitum(dic)
    print(result)
    count = 0
    for r in result:
        count += r
    print(count)
    print(len(result))
main()