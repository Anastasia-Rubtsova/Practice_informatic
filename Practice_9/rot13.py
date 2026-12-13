def rot13(text):
    result = []
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr(ord("a") + (ord(ch) - ord("a") + 13) % 26))
        elif "A" <= ch <= "Z":
            result.append(chr(ord("A") + (ord(ch) - ord("A") + 13) % 26))
        else:
            result.append(ch)
    return "".join(result)
