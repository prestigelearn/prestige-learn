
score = 0
attempted = 0
ques = 1

print("Welcome to the Prestige Learn Python Quiz!")

while ques <= 3:

    print("\nQuestion:", ques)

    # Question 1
    if ques == 1:
        answer = input("What is Python? ")

        if answer.lower() == "python is a coding language":
            print("Correct!")
            score += 1
        else:
            print("Incorrect! Python is a coding language.")

    # Question 2
    elif ques == 2:
        answer = input("Is Python a coding language? True or False: ")

        if answer.lower() == "true":
            print("Correct!")
            score += 1
        else:
            print("Incorrect!")

    # Question 3
    elif ques == 3:
        answer = input("Is Python a human? True or False: ")

        if answer.lower() == "false":
            print("Correct!")
            score += 1
        else:
            print("Incorrect! Python is not a human.")

    # Count the question we just answered
    attempted += 1

    # Ask whether the student wants to continue
    if ques < 3:
        response = input("Do you want to continue? yes/no: ")

        if response.lower() == "no":
            break

    # Move to the next question
    ques += 1

# Calculate the final percentage
if attempted > 0:
    percent = (score / attempted) * 100

    print("\n---------- QUIZ RESULTS ----------")
    print("Questions attempted:", attempted)
    print("Correct answers:", score)
    print("Incorrect answers:", attempted - score)
    print("Final percentage:", percent, "%")

    if percent >= 60:
        print("Congratulations! You passed!")
    else:
        print("You did not pass. Keep practicing!")

else:
    print("No questions were attempted.")
