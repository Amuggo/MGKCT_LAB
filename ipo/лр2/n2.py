x = int(input("Введите х: "))
y = int(input("Введите y: "))

xOdd = x % 2 == 0
yOdd = y % 2 == 0
result = xOdd or yOdd

print("X или Y четны:", result)