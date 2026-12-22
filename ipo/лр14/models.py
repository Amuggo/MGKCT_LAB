from abc import ABC, abstractmethod
from math import isfinite

REGISTRY = {}

def register(cls):
    REGISTRY[cls.__name__] = cls
    return cls

class Measurable(ABC):
    @abstractmethod
    def measure(self):
        pass

@register
class Marker(Measurable):
    def __init__(self, value):
        self.value = value

    def measure(self):
        return abs(self.value)

@register
class MassParts(Measurable):
    def __init__(self, kg, grams):
        for v in (kg, grams):
            if type(v) not in (int, float) or not isfinite(v):
                raise ValueError('Нужно конечное число')
        self.kg, self.grams = kg, grams

    def __str__(self):
        return f'({self.kg:g} {self.grams:g})'

    def __add__(self, other):
        if not isinstance(other, MassParts):
            return NotImplemented
        return MassParts(self.kg + other.kg,
                         self.grams + other.grams)

    def __mul__(self, k):
        if type(k) not in (float, int):
            return NotImplemented
        if not isfinite(k):
            raise ValueError('Неверный множитель')
        return MassParts(self.kg * k, self.grams * k)

    __rmul__ = __mul__

    def __eq__(self, other):
        if not isinstance(other, MassParts):
            return NotImplemented
        return (self.kg == other.kg and
                self.grams == other.grams)

    def __lt__(self, other):
        if not isinstance(other, MassParts):
            return NotImplemented
        return self.measure() < other.measure()

    def measure(self):
        return abs(1000 * self.kg + self.grams)

    @property
    def metric(self):
        return self.measure()

    @classmethod
    def from_text(cls, text):
        kg, grams = map(float, text.split())
        return cls(kg, grams)

    @staticmethod
    def description():
        return 'Масса в килограммах и граммах'
