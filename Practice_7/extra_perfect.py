def extra_perfect(n):
    result = []
    for x in range(1, n + 1):
        if x % 2 == 1:
            result.append(x)
    return result
