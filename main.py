
from DATABASE.student_functions import (
    add_student,
    search_student,
    update_student,
    display_students
)

from DATABASE.storage import load_students


def main_menu():

    while True:
        print("\n===== PRESTIGE LEARN =====")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            search_student()

        elif choice == "3":
            update_student()

        elif choice == "4":
            display_students()

        elif choice == "5":
            print("Thank you for using Prestige Learn!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    load_students()
    main_menu()
