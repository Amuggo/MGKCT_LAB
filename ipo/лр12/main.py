class Device:
    def __init__(self, name, power, hours):
        if not name or not name.strip():
            raise ValueError("Название прибора не может быть пустым")
        if power < 0 or hours < 0:
            raise ValueError("Мощность и время не могут быть отрицательными")

        self.name = name
        self.power = power
        self.hours = hours

    def energy(self):
        return (self.power * self.hours) / 1000

    def add_hours(self, value):
        if value > 0:
            self.hours += value
        else:
            print(f"Отказ: нельзя добавить {value} ч. Значение должно быть больше 0.")

    def __str__(self):
        return (
            f"Прибор: {self.name} | Мощность: {self.power} Вт | "
            f"Время работы: {self.hours} ч | Расход: {self.energy()} кВт·ч"
        )

    def __del__(self):
        print(f"Прибор '{self.name}' удален из памяти.")


heater = Device("Обогреватель", 1000, 2)
lamp = Device("Лампа", 60, 0)

print("Начальное состояние")
print(heater)
print(lamp)

print("\n Добавляем 1 час обогревателю")
heater.add_hours(1)
print(heater) 

print("\n Пробуем добавить -1 час лампе ")
lamp.add_hours(-1)

print("\n Итоговое состояние")
print(heater)
print(lamp)
