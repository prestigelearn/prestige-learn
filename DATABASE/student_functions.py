from DATABASE.students import students

def add_student():

    while True:
        name = input("Enter student name: ").strip()

        if name.isalpha():
            break
    else:
        print("Name cannot be empty!")
    while True:
        try:
            grade = int(input("Enter student grade (9-12): "))

            if 9 <= grade <= 12:
                break
            else:
                print("Grade must be between 9 and 12.")
        except ValueError:
            print("Please enter a valid number!")
    subjects = input("Enter subjects separated by commas: ")

    subjects = [subject.strip() for subject in subjects.split(",")]

    student_id = "student" + str(len(students) + 1)

    students[student_id] = {
        "name": name,
        "grade": grade,
        "subjects": subjects
    }

    print("Student added successfully!")
add_student()
print(students)


def search_student():
    student_id=input("Enter student ID:")
    if student_id in students:
        print("Student found!")
        print(students[student_id])
    else:
        print("Student not found!")


def update_student():
    student_id1=input("Enter your student ID")
    if student_id1 in students:
        print("Student found")
        new_grade=int(input("Enter your new grade: "))
        students[student_id1]['grade']=new_grade
        print("Success!")
    else:
        print("Student not found. Please try again!")
update_student()


def display_students():

    print("\n--- ALL STUDENTS ---")

    for student_id, student_info in students.items():

        print("ID:", student_id)
        print("Name:", student_info["name"])
        print("Grade:", student_info["grade"])
        print("Subjects:", student_info["subjects"])
        print("--------------------")
display_students()
