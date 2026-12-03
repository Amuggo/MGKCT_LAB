A = int(input("Введите А (1/0): ")) == 1
B = int(input("Введите B (1/0): ")) == 1
C = int(input("Введите C (1/0): ")) == 1

result = (not A or B) and C

print(result)