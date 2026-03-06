import random

DESCRIPTION = "Какое число пропущено в прогрессии?"

def generate_round():
    start = random.randint(1, 20)
    step = random.randint(2, 10)
    length = random.randint(5, 10)
    
    progression = [str(start + i * step) for i in range(length)]
    
    hidden_index = random.randint(0, length - 1)
    answer = progression[hidden_index]
    
    progression[hidden_index] = ".."
    question = " ".join(progression)
    
    return question, answer
