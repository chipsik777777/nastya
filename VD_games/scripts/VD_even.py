import random

def play_even_game():
    print("добро пожаловать в VD-games!")
    name = input("как вас зовут?")
    print(f"здравствуй, {name}!")
    
    print('Напиши "да" если число четное, если не четное то "нет".')
    
    rounds_to_win = 3
    correct_answers_count = 0

    while correct_answers_count < rounds_to_win:
        number = random.randint(1, 100)
        print(f"вопрос: {number}")
        
        user_answer = input("ваш ответ: ").strip().lower()
        
        is_even = (number % 2 == 0)
        correct_answer = "да" if is_even else "нет"
        
        if user_answer == correct_answer:
            print("все верно!")
            correct_answers_count += 1
        else:
            print(f"'{user_answer}' Ответ не верный ;(. Верный ответ был '{correct_answer}'.")
            print(f"давай попробуем снова, {name}!")
            return 

    print(f"поздравляем, {name}!")

if __name__ == "__main__":
    play_even_game()
