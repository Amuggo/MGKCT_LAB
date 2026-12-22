from models import MassParts, REGISTRY, Measurable

class Incomplete(Measurable):
    pass

a = MassParts.from_text('1 200')
b = MassParts(0, 300)
assert a + b == MassParts(1, 500)
assert 2 * a == a * 2 == MassParts(2, 400)
assert a.metric == 1200 and b < a
assert a * 0 == MassParts(0, 0)
assert -1 * a == MassParts(-1, -200)
assert a == MassParts(1, 200) and b == MassParts(0, 300)
c = MassParts(0, 1200)
assert c != a and c.metric == a.metric
assert REGISTRY['MassParts'] is MassParts
print('k = -1:', -1 * a, 'k = 0:', 0 * a)
for test in (lambda: a + 1, lambda: a * '2',
             lambda: True * a, Incomplete,
             lambda: MassParts.from_text('1')):
    try:
        test()
    except (TypeError, ValueError) as e:
        print(type(e).__name__, e)
    else:
        raise AssertionError
print('Все проверки пройдены')
