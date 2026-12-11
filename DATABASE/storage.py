
import json
from DATABASE.students import students
from DATABASE.logger import logging

FILE_PATH = "students.json"


def save_students():
    try:
        with open(FILE_PATH, "w") as file:
            json.dump(students, file, indent=4)

        logging.info("Student database saved successfully.")

    except OSError as error:
        print("Error saving students:", error)
        logging.error("Error saving student database: %s", error)


def load_students():
    try:
        with open(FILE_PATH, "r") as file:
            saved_students = json.load(file)

            students.clear()
            students.update(saved_students)

        logging.info("Student database loaded successfully.")

    except FileNotFoundError:
        print("Student database not found. Creating a new one.")
        logging.warning("Student database not found.")
        save_students()

    except json.JSONDecodeError:
        print("Error: Student database contains invalid JSON.")
        logging.error("Student database contains invalid JSON.")

    except OSError as error:
        print("Error loading students:", error)
        logging.error("Error loading student database: %s", error)
