import random

number = random.randint(1, 10)
guess = int(input("Угадай число от 1 до 10, есть 3 попытки: "))

if guess == number:
    print("Поздравляю! Ты угадал!")
else:
    if number < guess:
        (input("загаданное число меньше, введи что-нибудь чтобы продолжить"))
    if number > guess:
        (input("загаданное число больше, введи что-нибудь чтобы продолжить"))
    guess = int(input("Угадай число от 1 до 10, есть 2 попытки: "))
    if guess == number:
        print("Поздравляю! Ты угадал!")
    else:
        if number < guess:
            (input("загаданное число меньше, введи что-нибудь чтобы продолжить"))
        if number > guess:
            (input("загаданное число больше, введи что-нибудь чтобы продолжить"))
        
        guess = int(input("Угадай число от 1 до 10, есть 1 попытки: "))
        if guess == number:
            print("Поздравляю! Ты угадал!")
        else:
            if number < guess:
                (input("загаданное число меньше, введи что-нибудь чтобы продолжить"))
            if number > guess:
                (input("загаданное число больше, введи что-нибудь чтобы продолжить"))
            guess = int(input(f"Не угадал! Я загадал число {number}"))

