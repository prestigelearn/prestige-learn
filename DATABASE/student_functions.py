
from DATABASE.students import students
from DATABASE.storage import save_students
from DATABASE.student import Student
from DATABASE.logger import logging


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
    subjects = [
        subject.strip()
        for subject in subjects.split(",")
        if subject.strip()
    ]

    student_id = "student" + str(len(students) + 1)

    student = Student(student_id, name, grade, subjects)

    students[student_id] = {
        "name": student.name,
        "grade": student.grade,
        "subjects": student.subjects
    }

    save_students()

    logging.info("A new student was added successfully.")

    print(f"Student {student.name} added successfully!")
    print("Student ID:", student.student_id)


def search_student():
    student_id = input("Enter student ID: ").strip()

    if student_id in students:
        details = students[student_id]

        student = Student(
            student_id,
            details["name"],
            details["grade"],
            details["subjects"]
        )

        logging.info("A student record was searched successfully.")

        print("Student found!")
        student.display_info()

    else:
        logging.warning("A search was attempted for a student record that was not found.")
        print("Student not found!")


def update_student():
    student_id = input("Enter your student ID: ").strip()

    if student_id in students:
        details = students[student_id]

        student = Student(
            student_id,
            details["name"],
            details["grade"],
            details["subjects"]
        )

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

        student.update_grade(new_grade)

        students[student_id]["grade"] = student.grade

        save_students()

        logging.info("A student record was updated successfully.")

        print("Student updated successfully!")

    else:
        logging.warning("An update was attempted for a student record that was not found.")
        print("Student not found. Please try again!")


def display_students():
    if not students:
        logging.warning("Attempted to display students, but no records exist.")
        print("No students registered yet.")
        return

    logging.info("Student records were displayed.")

    for student_id, details in students.items():

        student = Student(
            student_id,
            details["name"],
            details["grade"],
            details["subjects"]
        )

        print()
        student.display_info()
