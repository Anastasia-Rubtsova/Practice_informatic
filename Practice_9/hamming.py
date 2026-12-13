def hamming_distance(s1, s2):
    count = 0
    for a, b in zip(s1, s2):
        if a != b:
            count += 1
    return count
