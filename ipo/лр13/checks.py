# И. А. Жуковский, 98ТП, вариант 7
from main13 import summarize, Device, SavingDevice
from models import StandbyDevice, RepeatedDevice

a = Device('Утюг', 1000, 2)
b = SavingDevice('Лампа', 1000, 2, 25)
c = StandbyDevice('ПК', 1000, 2, 0.5)
d = RepeatedDevice('Сушилка', 1000, 2, 3)
for obj, value in zip([a, b, c, d], [2, 1.5, 2.5, 6]):
    assert abs(obj.calculate() - value) < 0.000001
assert b.rename(' Свет ') and not b.rename(' ')
assert b.name == 'Свет'
assert summarize([]) == (0, None)
assert summarize([a]) == (2, a)
assert summarize([a, Device('Б', 1000, 2)]) == (4, a)
for percent in (0, 100):
    obj = SavingDevice('А', 1000, 1, percent)
    assert obj.calculate() == 1 - percent / 100
print('Все проверки пройдены')
