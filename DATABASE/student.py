
class Student:

    def __init__(self, student_id, name, grade, subjects):
        self.student_id = student_id
        self.name = name
        self.grade = grade
        self.subjects = subjects

    # Display all student information
    def display_info(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Grade:", self.grade)
        print("Subjects:", self.subjects)

    # Update student grade
    def update_grade(self, new_grade):
        self.grade = new_grade

    # Update student name
    def update_name(self, new_name):
        self.name = new_name

    # Check whether student belongs to a particular grade
    def is_in_grade(self, target_grade):
        return self.grade == target_grade

    # Display student as readable text
    def __str__(self):
        return f"{self.name} (ID: {self.student_id}), Grade: {self.grade}"

    # Display subjects
    def display_subjects(self):
        print("Subjects:", self.subjects)

    # Add a subject
    def add_subject(self, new_subject):
        self.subjects.append(new_subject)

    # Remove a subject
    def remove_subject(self, subject):
        if subject in self.subjects:
            self.subjects.remove(subject)
            print(subject, "removed successfully!")
        else:
            print("Subject not found!")
