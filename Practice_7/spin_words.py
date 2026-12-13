def spin_words(text):
    words = text.split()
    result = []
    for w in words:
        if len(w) >= 5:
            result.append(w[::-1])
        else:
            result.append(w)
    return " ".join(result)
