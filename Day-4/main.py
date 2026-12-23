from counting import get_input, load_barcodes, load_barcodes2, skip_blank, count_colors, trim_questions, modulo_test

def main():
    input = get_input("./input.txt")
    with open("./result.txt", "w") as f:
        f.write("")
    barcodes = load_barcodes(input)
    counter = 0
    counter_2 = 0
    counter_3 = 0
    for code in barcodes:
        if skip_blank(code) == 1:
            counter += 1
            counter_2 += 1
            with open("./result.txt", "a") as f:
                f.write(f"{code} {1}\n")
            continue
        trimmed_code = trim_questions(code)
        colors = count_colors(trimmed_code)
        if colors == 1:
            counter += colors
            counter_2 += 1
            with open("./result.txt", "a") as f:
                f.write(f"{code} {1}\n")
            continue
        if colors == len(trimmed_code):
            counter += len(trimmed_code)
            counter_2 += 1
            with open("./result.txt", "a") as f:
                f.write(f"{code} {len(trimmed_code)}\n")
            continue
        count = modulo_test(trimmed_code, colors)
        counter += count
        if len(trimmed_code) == 3:
            print(code, count)
        with open("./result.txt", "a") as f:
                    f.write(f"{code} {count}\n")
        counter_3 += 1
    print(counter, counter_2, counter_3, counter_2 + counter_3)

def main2():
    input = get_input("./input.txt")
    with open("./result.txt", "w") as f:
        f.write("")
    barcode = load_barcodes2(input)
    trimmed_code = trim_questions(barcode)
    print(modulo_test(trimmed_code, 2))

main2()