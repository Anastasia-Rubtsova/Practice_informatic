def caesar(text, shift):
    result = []
    for ch in text:
        if "a" <= ch <= "z":
            pos = (ord(ch) - ord("a") + shift) % 26
            result.append(chr(ord("a") + pos))
        elif "A" <= ch <= "Z":
            pos = (ord(ch) - ord("A") + shift) % 26
            result.append(chr(ord("A") + pos))
        else:
            result.append(ch)
    return "".join(result)
