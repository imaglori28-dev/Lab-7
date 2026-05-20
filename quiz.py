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
        Question("Who played Pennywise in the 1990 film 'It'?", "Tim Curry"),
        Question("What is the name of the fictional African country in 'Black Panther'?", "Wakanda"),
        Question("What is the name of the wizarding school in 'Harry Potter'?", "Hogwarts"),
        Question("Who played Lydia in Beetlejuice?", "Winona Ryder"),
        Question("Which animated film features a lion named Simba? A.Tarzan, B.The Lion King, C.The Jungle Book.", "B.The Lion King"),
        Question("What is the name of the fictional city in 'The Dark Knight'? A. Gotham City, B.Central City, C.Star City.", "A.Gotham City"),
        Question("Which movie is about a group of friends who went on a quest to find a treasure map? A.Stand by Me, B.Stranger Things, C.The Goonies", "C.The Goonies"),
        Question("Who played Joker in the 2008 film 'The Dark Knight?' A.Jared Leto, B.Heath Ledger, C.Jack Nicholson", "B.Heath Ledger"),
        Question("True or False:The film 'Jurassic Park' was directed by Steven Spielberg", "True. "),
        Question("True or False:The movie 'Frozen' was released after 'Moana'", "False.")
          
        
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