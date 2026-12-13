def reduce_fraction(fraction):
    a, b = fraction
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    return (a // x, b // x)
