# задача 7

def compare(m, n):
    if m > n:
        return "Number m > n"
    elif m < n:
        return "Number m < n"
    else:
        return "The numbers are equal"


if __name__ == "__main__":
    m = int(input("Введите число m: "))
    n = int(input("Введите число n: "))
    print(compare(m, n))
