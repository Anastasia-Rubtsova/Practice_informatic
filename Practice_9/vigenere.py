def _shift_vigenere(text, key, sign):
    shifts = [ord(ch.upper()) - ord("A") for ch in key]
    result = []
    j = 0
    for ch in text:
        if "a" <= ch <= "z":
            s = shifts[j % len(shifts)] * sign
            result.append(chr(ord("a") + (ord(ch) - ord("a") + s) % 26))
            j += 1
        elif "A" <= ch <= "Z":
            s = shifts[j % len(shifts)] * sign
            result.append(chr(ord("A") + (ord(ch) - ord("A") + s) % 26))
            j += 1
        else:
            result.append(ch)
    return "".join(result)


def vigenere_encrypt(text, key):
    return _shift_vigenere(text, key, 1)


def vigenere_decrypt(text, key):
    return _shift_vigenere(text, key, -1)
