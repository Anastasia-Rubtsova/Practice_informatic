# задача 15

def days_in_month(month, year):
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month == 2:
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            return 29
    return days[month - 1]


if __name__ == "__main__":
    user_month = int(input("Введите номер месяца (1-12): "))
    user_year = int(input("Введите четырехзначный год: "))
    print("Количество дней в этом месяце:", days_in_month(user_month, user_year))
