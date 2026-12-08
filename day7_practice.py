class Student:
    def __init__(self, name, grade, subject):
        self.name=name
        self.grade=grade
        self.subject=subject
    def display_info(self):
        print("Name: ", self.name)
        print("Grade: ", self.grade)
        print("Subject: ", self.subject)
    def change_subject(self, new_subject):
        self.subject=new_subject
student1=Student("Alex", 11, "Math")
student1.display_info()
student1.change_subject()
