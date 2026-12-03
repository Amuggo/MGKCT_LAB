def transfer_time(size, speed=10):
    return size/speed
def main():
    s = int(input("Введите размер: "))
    print(f"Скорость: {transfer_time(s)}")

if __name__ == "__main__":
    main()