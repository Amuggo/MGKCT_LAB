procent = int(input("Введите процент загрузки: "))

if not(0 <= procent <= 100):
    print("Ошибка")

if (procent < 30):
    print("Низкая")
if (30 <= procent <= 69):
    print("Нормальная")
if (70 <= procent <= 89):
    print("Высокая")
if (90 <= procent <= 100):
    print("Критическая")