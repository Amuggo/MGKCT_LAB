planned = int(input("План выпуска:")) #N4
made = int(input("Сделано:"))

percent = (made / planned) * 100

print("Запланировано", planned, "сделано", made)
if (made > planned):
    print(made, ">", planned)
if (planned < made):
    print(made, "<", planned)
if (planned == made):
    print(made, "=", planned)
print("В процентах от плана сделано", percent, "%")