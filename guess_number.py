import random

secret = random.randint(1, 10)
number = None

while number != secret:
    number = int(input("Введите число: "))
    if number < secret:
        print("Число меньше")
    elif number > secret:
        print("Число больше")

print("Поздравляем! Вы угадали!")
