import time

def power(base, exp):
    """Возводит число в степень с помощью рекурсии."""
    if exp < 0:
        raise ValueError("Степень должна быть неотрицательной")
    if exp == 0:
        return 1
    return base * power(base, exp - 1)

def power_loop(base, exp):
    """Возводит число в степень с помощью цикла."""
    if exp < 0:
        raise ValueError("Степень должна быть неотрицательной")
    result = 1
    for i in range(exp):
        result = result * base
    return result

def compare_speed(base, exp):
    """Сравнивает время выполнения трёх способов."""
    count = 10000

    start = time.perf_counter()
    for i in range(count):
        result1 = power(base, exp)
    time1 = time.perf_counter() - start

    start = time.perf_counter()
    for i in range(count):
        result2 = power_loop(base, exp)
    time2 = time.perf_counter() - start

    start = time.perf_counter()
    for i in range(count):
        result3 = base ** exp
    time3 = time.perf_counter() - start

    print(f"Рекурсия: {result1}, время: {time1:.6f} с")
    print(f"Цикл: {result2}, время: {time2:.6f} с")
    print(f"Оператор **: {result3}, время: {time3:.6f} с")