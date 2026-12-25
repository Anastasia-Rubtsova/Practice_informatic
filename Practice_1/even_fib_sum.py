def even_fib_sum(limit):
    a, b = 1, 2
    total_sum = 0
    while a <= limit:
        if a % 2 == 0:
            total_sum += a
        a, b = b, a + b
    return total_sum


if __name__ == "__main__":
    limit = int(input("Введите максимальное значение числа (лимит): "))
    print(f"Сумма чётных чисел равна: {even_fib_sum(limit)}")
