import sys

kvt = int(input("Введите кВт: "))
cost = 0

if (kvt < 0):
    print("Ошибка, неправильно введено число")
    sys.exit()
if (kvt <= 100):
    cost = kvt*0.2
elif (kvt <= 300):
    cost = (100*0.2) + ((kvt-100)*0.3)
else:
    cost = (100*0.2) + (200*0.3) + ((kvt-300)*0.45)

print("Стоимость:", cost)
