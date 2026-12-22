from models import REGISTRY, MassParts

def main():
    print(MassParts.description())
    a = MassParts.from_text(input('A: '))
    b = MassParts.from_text(input('B: '))
    k = float(input('k: '))
    print('A + B =', a + b)
    print('A * k =', a * k, 'k * A =', k * a)
    print('measure(A) =', a.metric)
    items = [a, b, MassParts(0, 0), MassParts(1, 0),
             MassParts(0, 1000)]
    print('По возрастанию:', *sorted(items))
    mixed = [REGISTRY['MassParts'](1, 200),
             REGISTRY['Marker'](-7)]
    print([obj.measure() for obj in mixed])

if __name__ == '__main__':
    try:
        main()
    except ValueError as e:
        print('Ошибка ввода:', e)
