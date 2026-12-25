# задача 12

def shortest_distance(kilometers, meters):
    return min(kilometers * 1000, meters)


if __name__ == "__main__":
    user_km = float(input("Введите расстояние в километрах: "))
    user_m = float(input("Введите расстояние в метрах: "))
    print("Наименьшее расстояние в метрах:", shortest_distance(user_km, user_m))
