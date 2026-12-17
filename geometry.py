import math

def circle(radius, precision=2):
    """Вычисляет площадь круга."""
    pi = round(math.pi, precision)
    return pi * radius ** 2

def rectangle(a, b):
    """Вычисляет площадь прямоугольника."""
    return a * b

def triangle(base, height):
    """Вычисляет площадь треугольника."""
    return base * height / 2