import random
questions = [
    "What is the capital of France? (1) Paris (2) Lyon (3) Marseille (4) Nice",
    "What is the capital of Italy? (1) Milan (2) Venice (3) Rome (4) Naples",
    "What is the capital of Spain? (1) Barcelona (2) Seville (3) Madrid (4) Valencia",
    "What is the capital of Portugal? (1) Porto (2) Lisbon (3) Faro (4) Braga",
    "What is the capital of Greece? (1) Thessaloniki (2) Athens (3) Patras (4) Heraklion",
    "What is the capital of Netherlands? (1) Rotterdam (2) Utrecht (3) Eindhoven (4) Amsterdam",
    "What is the capital of Belgium? (1) Antwerp (2) Bruges (3) Brussels (4) Ghent",
    "What is the capital of Switzerland? (1) Zurich (2) Geneva (3) Basel (4) Bern",
    "What is the capital of Austria? (1) Salzburg (2) Vienna (3) Graz (4) Innsbruck",
    "What is the capital of Canada? (1) Toronto (2) Vancouver (3) Ottawa (4) Montreal",
    "What is the capital of Brazil? (1) Rio de Janeiro (2) São Paulo (3) Brasília (4) Salvador",
    "What is the capital of Japan? (1) Osaka (2) Tokyo (3) Kyoto (4) Hiroshima",
    "What is the capital of Australia? (1) Sydney (2) Melbourne (3) Canberra (4) Perth",
    "What is the capital of India? (1) Mumbai (2) New Delhi (3) Bangalore (4) Chennai",
    "What is the capital of Egypt? (1) Alexandria (2) Giza (3) Cairo (4) Luxor",
    "What is the capital of Mexico? (1) Guadalajara (2) Monterrey (3) Cancún (4) Mexico City",
    "What is the capital of Argentina? (1) Córdoba (2) Rosario (3) Mendoza (4) Buenos Aires",
    "What is the capital of South Korea? (1) Busan (2) Incheon (3) Seoul (4) Daegu",
    "What is the capital of Sweden? (1) Gothenburg (2) Malmö (3) Uppsala (4) Stockholm",
    "What is the capital of Norway? (1) Bergen (2) Oslo (3) Trondheim (4) Stavanger"
]

answers = [1, 3, 3, 2, 2, 4, 3, 4, 2, 3, 3, 2, 3, 2, 3, 4, 4, 3, 4, 2]


def get_random_question()-> int:
    # Returns a random index from the questions list
    random_question = random.randint(0,len(questions)-1)
    return random_question


def display_question(index)-> int:
    # Prints the question at the given index
    print(questions[index])



def get_user_choice()-> int:
    # Gets input from the user (1–4)
    while True:
        choice = input("Enter answer between 1-4: ")

        try:
            choice = int(choice)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if choice in range(1,5):
            return choice


# Returns the user’s choice as an integer


def user_answer_is_correct(index, user_choice)-> bool:
    # Returns True if the answer is correct
    # Returns False otherwise
    return answers[index] == user_choice
def check_if_score_is_5(score)-> bool:
    # Returns True if score == 5
    return score == 5
def check_if_miss_is_3(miss)-> bool:
     # Returns True if miss == 3
     return miss == 3

def remove_question(question_index)-> None:
    questions.remove(questions[question_index])
    answers.remove(answers[question_index])


score = 0
miss = 0

while True:
    question_index = get_random_question()
    display_question(question_index)

    user_choice = get_user_choice()


    if user_answer_is_correct(question_index, user_choice):
        score += 1
        print('You are correct')
        print("***********************")
    else:
        miss += 1
        correct_ans = questions[question_index].split()
        i = correct_ans.index(f"({str(answers[question_index])})")
        answer = correct_ans[i+1]
        print(f"The correct answer is {answer}")
        print('You are wrong!')
        print("***********************")

    # remove the used question so it will not appear again
    remove_question(question_index)

    if check_if_score_is_5(score):
        print('WINNER !!!')
        break

    if check_if_miss_is_3(miss):
        print('YOU LOST !!!')
        break
