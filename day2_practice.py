student_name="Erik"
grade=11
study_hours=2.5
is_learning_python=True
print(student_name)
print(grade)
print(study_hours)
print(is_learning_python)
print(type(student_name))
print(type(grade))
print(type(study_hours))
print(type(is_learning_python))
def welcome_student():
    print("Welcome to Prestige Learn!")
    print("Your AI tutor is ready.")
    print("Have a productive day!")

welcome_student()
def student_profile(name,grade,subject):
    print("Student: ", name)
    print("Grade: ", grade)
    print("Favourite Subject: ", subject)

student_profile("Alex", 11, "Computer Science")
def calculate_total(a,b):
    total=a+b
    return total
result=calculate_total(15,25)
print(result)

subjects = ["Math", "Physics", "Chemistry"]

print(subjects)

subjects.append("Computer Science")

print(subjects)

print(subjects[0])
print(subjects[3])
subjects.append("Build an AI learning platform")
print(subjects)

student = {
    "name": "Alex",
    "grade": 11,
    "country": "USA",
    "learning": "Python",
    "goal": "Build Prestige Learn"
}
print(student["name"])
print(student["country"])
