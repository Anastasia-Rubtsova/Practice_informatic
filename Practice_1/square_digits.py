def square_digits(n):
    result = ""
    for char in str(n):
        digit = int(char)
        result += str(digit ** 2)
    return int(result)


if __name__ == "__main__":
    n = int(input("Введите число: "))
    print("Результат:", square_digits(n))
