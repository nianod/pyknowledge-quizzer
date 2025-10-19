import random
 
questions = {
    "Who is the greatest rapper of all time?": "drake",
    "Which operating system do hackers use?": "linux",
    "Who was the first President of the USA?": "george washington",
    "Which IDE is ideal for Python programming?": "pycharm",
    "Which platform helps developers collaborate?": "github",
    "What does CPU stand for?": "central processing unit",
    "What language does the web browser understand natively?": "javascript",
    "What is the largest planet in our solar system?": "jupiter",
    "Who wrote the play 'Romeo and Juliet'?": "william shakespeare",
    "What year did World War II end?": "1945",
    "What does HTML stand for?": "hypertext markup language",
    "Which company developed the iPhone?": "apple",
    "What is the capital city of Japan?": "tokyo",
    "What does AI stand for?": "artificial intelligence",
    "What is the fastest land animal?": "cheetah",
    "Who painted the Mona Lisa?": "leonardo da vinci",
    "Which continent is the Sahara Desert located on?": "africa",
    "What gas do humans need to survive?": "oxygen",
    "which programming language powers AI?": "Python",
    "What is the national sport of Japan?": "sumo wrestling",
    "Who discovered gravity when an apple fell from a tree?": "isaac newton"
}


def the_game():
    quizs = list(questions.keys())
    scores = 0
    number_of_questions = 4

    selected_questions = random.sample(quizs, number_of_questions)

    for index, question in enumerate(selected_questions):
        print(f"{index + 1}. {question}")
        user_answer = input("Type your answer: ").lower().strip()

        correct_ans = questions[question].lower()


        if user_answer == correct_ans:
            print('Correct!!\n')
            scores += 1
        else: 
            print(f"Nice try, but the correct answer is: {questions[question]}\n")


    print(f"You got {scores} out of {number_of_questions} correct!")

 
    play_again = input("Do you want to play again? (yes/no): ").lower().strip()

    if play_again == "yes":
        the_game()

    else:
        print("Thanks for playing! 👋")


the_game()
