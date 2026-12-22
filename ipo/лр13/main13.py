# И. А. Жуковский, 98ТП, вариант 7
from models import Device, SavingDevice, StandbyDevice
from models import RepeatedDevice
from math import isfinite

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



def read(cls, field=''):
    name = input('Название: ').strip()
    p = float(input('Вт: '))
    h = float(input('Часы: '))
    args = []
    if field:
        cast = int if field == 'runs' else float
        args.append(cast(input(field + ': ')))
    if not name or not all(isfinite(v) and v >= 0
                           for v in [p, h] + args):
        raise ValueError('Неверные данные')
    if field == 'saving' and args[0] > 100:
        raise ValueError('Экономия больше 100%')
    if field == 'runs' and not args[0]:
        raise ValueError('Нет запусков')
    return cls(name, p, h, *args)


def main():
    eco = read(SavingDevice, 'saving')
    print(eco.rename('Обогреватель'), eco.rename(''), eco.name)
    items = [read(Device), eco,
             read(StandbyDevice, 'standby_kwh'),
             SavingDevice('Лампа', 100, 2, 50),
             StandbyDevice('Плитка', 1250, 2, 0)]
    show(items)
    print('Пустой список:', summarize([]))
    items.append(read(RepeatedDevice, 'runs'))
    show(items)


if __name__ == '__main__':
    try:
        main()
    except ValueError as error:
        print(error)
