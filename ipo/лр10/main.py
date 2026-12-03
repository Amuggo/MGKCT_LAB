from modules import norm, first, imt, maths

def main():
    print(f"Строка без пробелов: {norm(" Уауа ")}")
    print(f"Первые три элемента списка (1, 2, 3, 4, 5): {first((1, 2, 3, 4, 5))}")
    print(f"Имт при 165см и 45кг: {imt(1.65, 45)} ")
    print(f"Площадь и обьем: {maths(2, 3, 4)}")

if __name__ == "__main__":
    main()