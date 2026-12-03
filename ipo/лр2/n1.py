n = int(input("Введите n: "))

in_range = (20 <= n <= 40)
kratn = (n % 4 == 0)
result = in_range and kratn

print("Число от 20 до 40 включительно и кратно 4:", result)