import math
from abc import ABC, abstractmethod


class Shape(ABC):
    """Базовый интерфейс для всех фигур."""

    @abstractmethod
    def area(self) -> float:
        """Вычислить площадь фигуры."""
        pass


class Circle(Shape):
    """Класс для круга."""

    def __init__(self, radius: float):
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным числом")
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2


class Triangle(Shape):
    """Класс для треугольника."""

    def __init__(self, a: float, b: float, c: float):
        if min(a, b, c) <= 0:
            raise ValueError("Стороны должны быть положительными числами")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Треугольник с такими сторонами невозможен")
        self.a, self.b, self.c = a, b, c

    def area(self) -> float:
        # формула Герона
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def is_right(self) -> bool:
        """Проверка, является ли треугольник прямоугольным."""
        sides = sorted([self.a, self.b, self.c])
        return math.isclose(sides[0] ** 2 + sides[1] ** 2, sides[2] ** 2, rel_tol=1e-9)
