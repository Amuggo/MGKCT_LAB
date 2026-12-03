arr = [0, 0, 0, 0, 0]
max = 0
for i in range(len(arr)):
    arr[i] = int(input("Введите возраст: "))
for x in arr[0:]:
    if max <= x:
        max = x
print(max)
