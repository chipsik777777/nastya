import prompt

ROUNDS_COUNT = 3

def run_game(game):
    print("Добро пожаловать в VD games!")
    name = prompt.string('Как вас зовут? ')
    print(f"Здравствуй, {name}!")
    print(game.DESCRIPTION)

    for _ in range(ROUNDS_COUNT):
        question, correct_answer = game.generate_round()
        print(f"Вопрос: {question}")
        user_answer = prompt.string("Ваш ответ: ")

        if user_answer == str(correct_answer):
            print("Все верно!")
        else:
            print(f"'{user_answer}' Ответ не верный ;(. Верный ответ был '{correct_answer}'.")
            print(f"Давайте попробуем снова, {name}!")
            return

    print(f"Поздравляем, {name}!")
