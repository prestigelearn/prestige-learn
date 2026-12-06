
from DATABASE.students import students
from DATABASE.storage import save_students


def add_student():
    while True:
        name = input("Enter student name: ").strip()

        if name and name.replace(" ", "").isalpha():
            break
        else:
            print("Please enter a valid name!")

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
    subjects = [subject.strip() for subject in subjects.split(",") if subject.strip()]

    student_id = "student" + str(len(students) + 1)

    students[student_id] = {
        "name": name,
        "grade": grade,
        "subjects": subjects
    }

    save_students()
    print(f"Student {name} added successfully!")
    print("Student ID:", student_id)


def search_student():
    student_id = input("Enter student ID: ").strip()

    if student_id in students:
        print("Student found!")
        print(students[student_id])
    else:
        print("Student not found!")


def update_student():
    student_id = input("Enter your student ID: ").strip()

    if student_id in students:
        print("Student found!")

        while True:
            try:
                new_grade = int(input("Enter your new grade (9-12): "))

                if 9 <= new_grade <= 12:
                    break
                else:
                    print("Grade must be between 9 and 12.")

            except ValueError:
                print("Please enter a valid number!")

        students[student_id]["grade"] = new_grade

        save_students()
        print("Student updated successfully!")

    else:
        print("Student not found. Please try again!")


def display_students():
    if not students:
        print("No students registered yet.")
        return

    for student_id, details in students.items():
        print(f"\nID: {student_id}")
        print("Name:", details["name"])
        print("Grade:", details["grade"])
        print("Subjects:", ", ".join(details["subjects"]))
