# Student information
student = {
    "name": "Erik",
    "grade": 11,
    "subjects": ["Algebra 2", "Conceptual Physics", "Computer Science Info Systems"]
}

# Function to display student information
def display_profile(profile):
    print("Welcome to Prestige Learn!")
    print("Student:", profile["name"])
    print("Grade:", profile["grade"])
    print("Subjects:", profile["subjects"])

# Function to calculate quiz score
def calculate_score(correct, total):
    score = (correct / total) * 100
    return score

# Display profile
display_profile(student)

# Calculate quiz score
result = calculate_score(9, 10)

print("Quiz Score:", result, "%")