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

#Задание 3
from math_utils import gcd, lcm, is_perfect
print("НОД чисел 48 и 18:", gcd(48, 18))
print("НОК чисел 48 и 18:", lcm(48, 18))
print("Проверка числа 28 на совершенность:", is_perfect(28))