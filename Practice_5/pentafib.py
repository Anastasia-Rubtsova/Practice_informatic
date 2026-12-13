def count_odd_pentafib(n):
    if n == 0:
        return 0
    seq = [0, 1, 1, 2, 4]
    for i in range(5, n + 1):
        seq.append(seq[i - 1] + seq[i - 2] + seq[i - 3] + seq[i - 4] + seq[i - 5])
    odd_values = set()
    for x in seq[: n + 1]:
        if x % 2 == 1:
            odd_values.add(x)
    return len(odd_values)
