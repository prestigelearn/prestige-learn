import json
students=[
    {"name":"Alex", "grade":11, "subject":"Python"
     },
    
    {"name":"John",
     "grade":10,
     "subject":"Physics" },
    {"name":"Sarah",
     "grade":12,
     "subject":"Mathematics" }
]
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)


with open("students.json", "r") as file:
    student=json.load(file)

for student in student:
    print(student["name"],student["grade"],student["subject"])




