#N1
import math

a = float(input("Введите первый катет: "))
b = float(input("Введите второй катет: "))

c = math.sqrt(a**2 + b**2)
p = a + b + c
s = 0.5 * a * b

print("Гипотенуза, периметр, площадь: ", c, p, s)