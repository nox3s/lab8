# #Задание 1
# #объявление функции
# def is_prime(n: int) -> bool:
#     #Проверка, является ли число n простым
#     if n < 2: 
#         return False
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
# # вывод простых чисел от 1 до 20
# for num in range(1, 20):
#     if is_prime(num):
#         print(num, end=" ")

# #задание 2
# # объявление функции
# def factorial(n: int) -> int:
#     # вычисление факториала числа n рекурсивно
#     if n <= 1:
#         return 1
#     return n * factorial(n - 1)

# #итеративная версия функции факториала
# def factorial_iter(n: int) -> int:
#     #Итеративное вычисление факториала числа n
#     result = 1
#     for i in range(1, n + 1):
#         result *= i
#     return result
# #вывод результатов
# print("Рекурсивный факториал 5:", factorial(5))
# print("Итеративный факториал 5:", factorial_iter(5))

# #Задание 3
# from math_utils import gcd, lcm, is_perfect
# print("НОД чисел 48 и 18:", gcd(48, 18))
# print("НОК чисел 48 и 18:", lcm(48, 18))
# print("Проверка числа 28 на совершенность:", is_perfect(28))

#Задание 4
def sum_digits(n: int) -> int:
    """Сумма цифр числа."""
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)


def reverse_string(s: str) -> str:
    """Переворот строки."""
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]


def is_palindrome(s: str) -> bool:
    """Проверка палиндрома."""
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])


def binary_search(arr, target, low=0, high=None):
    """Бинарный поиск."""
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)
    else:
        return binary_search(arr, target, low, mid - 1)


# Тесты
print(sum_digits(12345))            # 15
print(reverse_string("Python"))    # nohtyP
print(is_palindrome("racecar"))     # True
print(binary_search([1,2,3,4,5], 3))  # 2