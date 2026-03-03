import random

DESCRIPTION = "Какой результат вычисления?"

def generate_round():
    num1 = random.randint(1, 20)
    num2 = random.randint(1, 20)
    operator = random.choice(['+', '-', '*'])
    
    question = f"{num1} {operator} {num2}"
    
    match operator:
        case '+':
            answer = num1 + num2
        case '-':
            answer = num1 - num2
        case '*':
            answer = num1 * num2
            
    return question, answer
