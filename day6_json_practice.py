import json
student={
    "name":"Alex",
    "grade":11,
    "subject":"Python"
}
with open("student.json","w") as file:
    json.dump(student,file, indent=4)
with open("student.json","r") as file:
  student=json.load(file)
print(student["name"])
print(student["grade"])

import json

students = [
    {
        "name": "Alex",
        "grade": 11
    },
    {
        "name": "John",
        "grade": 10
    },
    {
        "name": "Sarah",
        "grade": 12
    }
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)