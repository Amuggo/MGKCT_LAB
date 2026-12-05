s = input("Введите строку: ").split()
max = 0
fM = False
n = 0
maxWord = ""

for word in s:
    if (len(word) > max):
        max = len(word)
for word in s:
    if (len(word) == max):
        n += 1
        if (fM == False):
            maxWord = word
            fM = True

print(f"Длинных слов: {n}, первое длинное: {maxWord}")