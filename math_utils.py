# объявление функции
def gcd(a: int, b: int) -> int:
    # вычисление наибольшего общего делителя (НОД) чисел (алгоритм Евклида)
    while b != 0:
        a, b = b, a % b
    return a

# функция НОК двух чисел
def lcm(a: int, b: int) -> int:
    # вычисление НОК чисел
    return abs(a * b) // gcd(a, b)

#функция проверки совершенного числа
def is_perfect(n: int) -> bool:
    # проверка, является ли число n совершенным
    if n < 2:
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0)
    return divisors_sum == n
