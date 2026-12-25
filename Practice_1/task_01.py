# задача 1

def meters_to_centimeters(meters):
    return meters * 100


if __name__ == "__main__":
    meters = float(input("Введите метры: "))
    print("Distance in centimeters:", meters_to_centimeters(meters))
