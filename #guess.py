import random # Библиотека рандом
import sys
while True:
    won = False
    #Выбор сложности
    complexity = input(
        "Which difficulty level will you choose? 1. Easy 2. Medium 3. Hard "
    ).strip()
    if complexity == '1':
        secret = random.randint(1, 50)
        max_attempts = 5
    elif complexity == '2':
        secret = random.randint(1,100)
        max_attempts = 8
    elif complexity == '3':
        secret = random.randint(1,200)
        max_attempts = 11
    else:  #Ошибка на случай ввода букв или больше числа 3
        print("(Name Error) Invalid request! Please select a value from 1 to 3.")
        continue
    #Кол-во попыток 
    for attempts in range(1, max_attempts + 1):
        while True:
            try:
                guess = int(
                input(
                f"What number has been chosen? Enter your guess. Attention! You are limited to {max_attempts} attempts. "
                )
            ) 
                break
            except ValueError: #Ошибка на случай неправильного ввода
                print("ERROR! Enter a number (no spaces)")
        left = max_attempts - attempts

        # Победа/подсказка меньше или больше
        if guess == secret:
            print(f"Well done!!!!! You did it! Number of attempts used {attempts}")
            won = True
            break
        elif guess < secret:
            print(f"Higher! Number of attempts remaining {left}")
        else:
            print(f"Lower! Number of attempts remaining {left}")

    if not won:
        print(f"Alas, your attempts have run out! A number had been chosen: {secret}.")

    while True: # Запрос на продолжение или выход с программы
        answer = (input("Continue? (Yes/No): ")).strip().lower()
        if answer == "no":
            print("End")
            sys.exit()
        elif answer == "yes":
            print("Let's continue")
            break
        else: #Предупреждение об ошибке
            print("Invalid value! Enter either yes or no")
            
