with open("students_notes.txt","w") as file:
    file.write("I am learning Python with Prestige Learn!")
with open("students_notes.txt","r") as file:
    content=file.read()
    print(content)