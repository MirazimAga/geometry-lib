# Geometry Library

🇷🇺 Библиотека на Python для поставки внешним клиентам.  
Умеет вычислять:
- площадь круга по радиусу;
- площадь треугольника по трём сторонам;
- проверять, является ли треугольник прямоугольным.

en A Python library for external clients.  
It can calculate:
- the area of a circle by its radius;
- the area of a triangle by its three sides;
- check if a triangle is right-angled.

## Пример использования / Usage example
```python
from geometry.shapes import Circle, Triangle

c = Circle(2)
print(c.area())  # 12.566...

t = Triangle(3, 4, 5)
print(t.area())       # 6.0
print(t.is_right())   # True
