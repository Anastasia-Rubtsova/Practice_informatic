# задача 11

def guests_by_seat(seats):
    n = len(seats)
    result = [0] * n
    for k in range(n):
        result[seats[k] - 1] = k + 1
    return result


if __name__ == "__main__":
    import random

    n = int(input("Введите количество мест: "))
    if 0 < n <= 20000:
        random_seats = random.sample(range(1, n + 1), n)
        print("Места (вход):", random_seats)
        print("Кто где сидит (ответ):", guests_by_seat(random_seats))
    else:
        print("Неверное количество мест (должно быть от 1 до 20 000)")
