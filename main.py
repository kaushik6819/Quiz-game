from data import question_data
from question_model import Questions
import random 
from quiz_brain import QuizBrain

question_bank = []

for i in range(len(question_data)):
    newQuestion=Questions(question_data[i]["text"],question_data[i]["answer"].lower())
    question_bank.append(newQuestion)


answer = QuizBrain(question_bank)
answer.next_question()
"""
is_on = True
count =0
answer =""
print("let's play buddy")
while (is_on):
    number = random.randint(0,len(question_bank))
    print(question_bank[number].text)
    answer = input("enter your answer (True or Flase): ")
    if answer == question_bank[number].answer:
        count += 1
    else:
        print("you losse")
        is_on = False
    
"""

