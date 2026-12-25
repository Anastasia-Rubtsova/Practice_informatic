# задача 4

def swap(a, b):
    return b, a


if __name__ == "__main__":
    a = int(input("Введите число 1: "))
    b = int(input("Введите число 2: "))
    a, b = swap(a, b)
    print(a, b)
