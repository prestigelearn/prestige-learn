
import json
from DATABASE.students import students

FILE_PATH = "students.json"


def save_students():
    try:
        with open(FILE_PATH, "w") as file:
            json.dump(students, file, indent=4)

    except OSError as error:
        print("Error saving students:", error)


def load_students():
    try:
        with open(FILE_PATH, "r") as file:
            saved_students = json.load(file)

            students.clear()
            students.update(saved_students)

    except FileNotFoundError:
        print("Student database not found. Creating a new one.")
        save_students()

    except json.JSONDecodeError:
        print("Error: Student database contains invalid JSON.")

    except OSError as error:
        print("Error loading students:", error)
