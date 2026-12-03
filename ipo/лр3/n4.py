import sys

print("1 USD: 3.02, 1 EUR: 3.4, 100 RUB: 3,5")

code = input("Введите целевую валюту (USD, EUR, RUB): ")
summa = int(input("Введите сумму в рублях: "))

if (code == "USD"):
    result = summa*3.02
elif (code == "EUR"):
    result = summa*3.4
elif (code == "RUB"):
    result = summa*27.8
else: 
    print("Ошибка")
    sys.exit()

print("Сумма в", code, ":", result)