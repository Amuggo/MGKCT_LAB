num = int(input("Введите номер месяца (1,2...): "))

if (num < 1 or num > 12):
    print("Ошибка")
elif (num == 2):
    print("28 дней")
elif (num in (4, 6, 9, 11)):
    print("30 дней")
else:
    print("31 день")