import sys

a = int(input("Первое число: "))
b = int(input("Второе число: "))

if (a <= 0 or b <= 0):
    print("Ошибка")
    sys.exit()

while b != 0:
    a, b = b, a % b

print("Наибольший общий делитель чисел:", a)