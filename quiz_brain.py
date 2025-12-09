import random

class QuizBrain:
    def __init__(self,question_list):
        self.question_number = 0
        self.question_list = question_list
        self.count = 0

    def next_question(self):
        current_question = self.question_list[self.question_number]
        is_on = True
       
        answer =""
        print("let's play buddy")
        while(is_on):
            
            if self.question_number > len(self.question_list):
                print(f"you have completed all question your score is {self.count}/{self.question_number}")
                is_on = False
            print(f"Q{self.question_number +1}. {self.question_list[self.question_number].text}")
            answer = input("enter your answer (True or Flase): ")
            if answer.lower() == self.question_list[self.question_number].answer.lower():
                print("you got it right!")
                print(f"The correct answer is {self.question_list[self.question_number].answer.title()}")
                self.count += 1
                self.question_number +=1
                print(f"Your current score is {self.count}/{self.question_number}")
                print("\n")
            else:
                print("That's Wrong")
                print(f"The correct answer is {self.question_list[self.question_number].answer.title()}")
                print(f"Your current score is {self.count}/{self.question_number}")
                self.question_number +=1
                print("\n")
                
               
        
    def still_has_question(self):
        if self.question_number > len(self.question_list):
            return False
        else:
            return True

    