#Задание 1
#объявление функции
def is_prime(n: int) -> bool:
    #Проверка, является ли число n простым
    if n < 2: 
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
# вывод простых чисел от 1 до 20
for num in range(1, 20):
    if is_prime(num):
        print(num, end=" ")
        
    