def last_survivor(text, positions):
    chars = list(text)
    for pos in positions:
        chars.pop(pos)
    return chars[0]
