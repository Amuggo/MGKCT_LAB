def fits_storage(required, capacity):
    return required <= capacity

def transfer_time(size, speed=10):
    return size/speed

def total_size(sizes):
    sum = 0
    for elem in sizes:
        sum += elem

    return sum


def main():
    size = list(map(int, input("Введите размеры файлов через пробел: ").split()))
    freeSpace = int(input("Введите свободное место "))
    speed = int(input("Введите скорость передачи "))

    isHopitz = fits_storage(total_size(size), freeSpace)
    if (isHopitz):
        print(f"Времени на копирование: {transfer_time(total_size(size), speed)}")
    else:
        print(f"Не хватит места!")

if __name__ == "__main__":
    main()