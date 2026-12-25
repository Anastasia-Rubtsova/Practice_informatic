# задача 3

def is_divisor(a, b):
    if a == 0:
        return False
    return b % a == 0


if __name__ == "__main__":
    a = int(input("Введите делитель: "))
    b = int(input("Введите делимое: "))
    print(is_divisor(a, b))
