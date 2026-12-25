# задача 2

def bytes_to_kilobytes(value):
    return value / 1024


def kilobytes_to_bytes(value):
    return value * 1024


if __name__ == "__main__":
    print("Выберите преобразование:")
    print("1: Байты в килобайты")
    print("2: Килобайты в байты")
    choice = input("Введите 1 или 2: ")

    if choice == "1":
        bytes_value = float(input("Введите байты: "))
        print(f"В килобайтах: {bytes_to_kilobytes(bytes_value):.2f}")
    elif choice == "2":
        k_bytes_value = float(input("Введите килобайты: "))
        print(f"В байтах: {kilobytes_to_bytes(k_bytes_value):.0f}")
    else:
        print("Неверный выбор!")
