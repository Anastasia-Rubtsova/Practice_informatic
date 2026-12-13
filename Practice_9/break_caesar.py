def break_caesar(ciphertext):
    best_text = ciphertext
    best_score = -1
    common = set("etaoin")
    for shift in range(26):
        decoded = []
        score = 0
        for ch in ciphertext:
            if "a" <= ch <= "z":
                c = chr(ord("a") + (ord(ch) - ord("a") - shift) % 26)
                decoded.append(c)
                if c in common:
                    score += 1
            elif "A" <= ch <= "Z":
                c = chr(ord("A") + (ord(ch) - ord("A") - shift) % 26)
                decoded.append(c)
                if c.lower() in common:
                    score += 1
            else:
                decoded.append(ch)
        if score > best_score:
            best_score = score
            best_text = "".join(decoded)
    return best_text
