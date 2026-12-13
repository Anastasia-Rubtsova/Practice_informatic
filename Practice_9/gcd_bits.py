def gcd_bit_count(x, y):
    a = abs(x)
    b = abs(y)
    while b != 0:
        a, b = b, a % b
    return bin(a).count("1")
