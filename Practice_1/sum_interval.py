def sum_interval(a, b):
    start = min(a, b)
    end = max(a, b)
    return (start + end) * (end - start + 1) // 2


if __name__ == "__main__":
    a = int(input("Введите начало диапазона: "))
    b = int(input("Введите конец диапазона: "))
    print("Сумма чисел в диапазоне:", sum_interval(a, b))
