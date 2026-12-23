from itertools import product

COLORS = ["r", "g", "b", "v", "y", "o"]
ALPHABET = COLORS + ["?"]


def modulo_test(code: str, min_k: int) -> int:
    l = len(code)
    for k in range(min_k, l):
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


def count_colors(code: str) -> int:
    return len({ch for ch in code if ch != "?"})


def ref_min_k_any_pattern(s: str) -> int:
    """Czy istnieje jakikolwiek wzorzec długości k (z dowolnych liter/dowolnego cyklu), który pasuje do s."""
    n = len(s)
    for k in range(1, n):
        ok = True
        for i in range(k):
            seen = {s[j] for j in range(i, n, k) if s[j] != "?"}
            if len(seen) > 1:
                ok = False
                break
        if ok:
            return k
    return n


def solve_like_main(code: str) -> int:
    if all(ch == "?" for ch in code):
        return 1
    trimmed = code.strip("?")
    colors = count_colors(trimmed)
    if colors == 1:
        return 1
    if colors == len(trimmed):
        return len(trimmed)
    return modulo_test(trimmed, colors)


mismatches = []
for length in range(1, 7):
    for chars in product(ALPHABET, repeat=length):
        code = "".join(chars)
        got = solve_like_main(code)
        exp = 1 if all(c == "?" for c in code) else ref_min_k_any_pattern(code.strip("?"))
        if got != exp:
            mismatches.append((code, got, exp))

print(f"Liczba rozbieżności: {len(mismatches)}")
for code, got, exp in mismatches[:20]:
    print(f"code={code!r} -> got={got}, expected={exp}")