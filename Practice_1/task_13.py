# задача 13

def multiplication_table(n):
    table = []
    for i in range(1, 11):
        table.append(f"{n} x {i} = {n * i}")
    return table


if __name__ == "__main__":
    user_number = int(input("Введите число для таблицы умножения: "))
    for line in multiplication_table(user_number):
        print(line)
