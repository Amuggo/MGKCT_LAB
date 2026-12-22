class Device:
    def __init__(self, name, power, hours):
        self.rename(name)
        self.power = power
        self.hours = hours

    def calculate(self):
        return self.power * self.hours / 1000

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Пустое название")
        self.name = new_name.strip()

    def __str__(self):
        return f"{self.name}: {self.calculate():g} кВт·ч"


class SavingDevice(Device):
    def __init__(self, name, power, hours, saving):
        super().__init__(name, power, hours)
        if not 0 <= saving <= 100:
            raise ValueError("Экономия вне диапазона")
        self.saving = saving

    def calculate(self):
        return super().calculate() * (1 - self.saving / 100)

    def __str__(self):
        return super().__str__() + f", экономия {self.saving}%"


class StandbyDevice(Device):
    def __init__(self, name, power, hours, standby_kwh):
        super().__init__(name, power, hours)
        self.standby_kwh = standby_kwh

    def calculate(self):
        return super().calculate() + self.standby_kwh

    def __str__(self):
        extra = f", ожидание {self.standby_kwh} кВт·ч"
        return super().__str__() + extra


eco = SavingDevice("Прибор", 1000, 2, 25)
eco.rename("Обогреватель")
print(eco)
try:
    eco.rename("")
except ValueError as error:
    print(error, "— имя сохранено:", eco.name)


def summarize(devices):
    total = 0
    best = None
    for device in devices:
        value = device.calculate()
        total += value
        if best is None or value > best.calculate():
            best = device
    return total, best


def show(devices):
    for device in devices:
        print(device)
    total, best = summarize(devices)
    print(f"Всего: {total:g} кВт·ч")
    print("Максимум:", best)


devices = [
    Device("Утюг", 1000, 2),
    eco,
    StandbyDevice("Компьютер", 1000, 2, 0.5),
    Device("Лампа", 20, 5),
    Device("Плитка", 1250, 2)
]
show(devices)
print("Пустой список:", summarize([]))


class RepeatedDevice(Device):
    def __init__(self, name, power, hours, runs):
        super().__init__(name, power, hours)
        if type(runs) is not int or runs <= 0:
            raise ValueError("Неверное число запусков")
        self.runs = runs

    def calculate(self):
        return super().calculate() * self.runs

    def __str__(self):
        return super().__str__() + f", запусков: {self.runs}"


devices.append(RepeatedDevice("Сушилка", 1000, 2, 3))
show(devices)
