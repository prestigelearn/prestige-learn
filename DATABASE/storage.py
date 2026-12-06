
import json
from DATABASE.students import students

FILE_PATH = "students.json"


def save_students():
    with open(FILE_PATH, "w") as file:
        json.dump(students, file, indent=4)


def load_students():
    try:
        with open(FILE_PATH, "r") as file:
            saved_students = json.load(file)

            students.clear()
            students.update(saved_students)

    except FileNotFoundError:
        save_students()
