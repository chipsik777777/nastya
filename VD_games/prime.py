import random

DESCRIPTION = 'Отечай "да", если данное число простое. Впротивном случае отвечай "нет".'

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def generate_round():
    number = random.randint(1, 100)
    question = str(number)
    answer = "да" if is_prime(number) else "нет"
    return question, answer
