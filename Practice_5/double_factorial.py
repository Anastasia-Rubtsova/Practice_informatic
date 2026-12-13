def double_factorial(n):
    result = 1
    while n > 1:
        result *= n
        n -= 2
    return result
