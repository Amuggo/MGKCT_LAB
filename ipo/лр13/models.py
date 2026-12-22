# И. А. Жуковский, 98ТП, вариант 7
class Device:
    def __init__(self, name, power, hours):
        if not self.rename(name) or min(power, hours) < 0:
            raise ValueError("Неверные данные")
        self.power = power
        self.hours = hours

    def calculate(self):
        return self.power * self.hours / 1000

    def rename(self, new_name):
        if not new_name.strip():
            return False
        self.name = new_name.strip()
        return True

    def __str__(self):
        return (f"{self.name}, {self.power:g} Вт, {self.hours:g} ч"
                f": {self.calculate():g} кВт·ч")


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
        if standby_kwh < 0:
            raise ValueError("Отрицательный расход")
        self.standby_kwh = standby_kwh

    def calculate(self):
        return super().calculate() + self.standby_kwh

    def __str__(self):
        extra = f", ожидание {self.standby_kwh} кВт·ч"
        return super().__str__() + extra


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
