from sort import get_input, dictionarize, build_chain

def main():
    lst = get_input("./input.txt")
    dic = dictionarize(lst)
    p =build_chain(dic)
    print(p)
    

main()