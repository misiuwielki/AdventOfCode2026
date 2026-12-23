ALLOWED = set("rgbvyo?")  # dopasuj litery kolorów do faktycznego zestawu w zadaniu

with open("./input.txt", "rb") as f:
    raw_lines = f.read().splitlines(keepends=True)

print(f"Liczba linii w pliku: {len(raw_lines)}")

for idx, raw in enumerate(raw_lines, start=1):
    has_crlf = raw.endswith(b"\r\n")
    has_cr = raw.endswith(b"\r") and not has_crlf
    stripped = raw.rstrip(b"\r\n")

    try:
        text = stripped.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"Linia {idx}: błąd dekodowania UTF-8: {exc} | {raw!r}")
        continue

    bad_chars = [ch for ch in text if ch not in ALLOWED]
    if has_crlf or has_cr or bad_chars or not text:
        print(
            f"Linia {idx}: text={text!r}, crlf={has_crlf}, cr={has_cr}, bad_chars={bad_chars}"
        )