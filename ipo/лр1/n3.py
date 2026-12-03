#N3
sm = int(input("Введите длину в сантиметрах:"))
meters = (sm // 100)
remaining_sm = sm % 100
mm = sm * 10
print("Длина (метры, сантиметры):", meters, "м,", remaining_sm, "см")
print("Длина в мм:", mm)