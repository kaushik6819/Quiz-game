while (is_on):
    number = random.randint(0,len(question_bank))
    print(question_bank[number].text)
    answer = input("enter your answer (True or Flase): ")
    if answer == question_bank[number].answer:
        count += 1
    else:
        print("you losse")
        is_on = False