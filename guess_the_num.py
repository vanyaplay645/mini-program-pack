import random

def guess_the_number():
    number = random.randint(1, 100)
    attempts = 0
    
    print("Я загадал число от 1 до 100. Попробуй угадать!")
    
    while True:
        try:
            guess = int(input("Твой вариант: "))
        except ValueError:
            print("Введи целое число!")
            continue
        
        attempts += 1
        
        if guess < number:
            print("Больше!")
        elif guess > number:
            print("Меньше!")
        else:
            print(f"Угадал! Число {number}. Попыток: {attempts}")
            break

guess_the_number()