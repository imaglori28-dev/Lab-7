import random

# Define a class for quiz questions
class Question:
    def __init__(self, prompt, answer):
        self.prompt = prompt
        self.answer = answer

    def check_answer(self, user_answer):
        return user_answer.lower() == self.answer.lower()
    

if __name__ == '__main__':
    print('welcome to Isabella\'s quiz!')

    if input('Do you want to play? (yes/no) ').lower() == 'yes':
        print('Great! Let\'s play.')
    else:
        print('Maybe next time!')
        exit()

    questions = [
        Question("What movie won the Oscar for Best Picture in 1994?", "Forrest Gump"),
        Question("Who played Pennywise in the 2017 film 'It'?", "Bill Skarsgård"),
        Question("What was the highest-grossing film of all time in 2020?", "Avatar"),
        Question("Who directed the film 'Inception'?", "Christopher Nolan"),
        Question("What is the name of the fictional African country in 'Black Panther'?", "Wakanda"),
        Question("What is the name of the wizarding school in 'Harry Potter'?", "Hogwarts"),
        Question("Who played the character of Jack Sparrow in the 'Pirates of the Caribbean' series?", "Johnny Depp"),
        Question("Who played Lydia in Beetlejuice?", "Winona Ryder"),
    ]

    random.shuffle(questions)
    score = 0

    for question in questions:
        response = input(question.prompt + ' ')
        if question.check_answer(response):
            print('correct!')
            score += 1
        else:
            print('incorrect...')

    print(f'congratulations you scored {score}!') 