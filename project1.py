students = int(input("enter total students: "))
data = []
for i in range(students):
    print(f"enter the data of stduent: {i+1}")
    name = input("Name: ")
    roll_num = int(input("roll number please: "))
    marks = int(input("marks: "))

    if marks > 95:
        grades = "A+"
    elif marks > 80:
        grades = "B"
    elif marks > 60:
        grades = "C"
    elif marks >= 33:
        grades = "C"
    else:
        grades = "F"

    student = {
        "name": name,
        "roll number": roll_num,
        "marks": marks,
        "grades": grades
    }
    data.append(student)
print("All students data: \n")

for s in data:
    print(f"{s["name"]} - Marks: {s["marks"]} - Grades: {s["grades"]} - Roll number: {s["roll number"]}")

for s in data:
    if s["marks"] >= 33:
        print(f"student {s["name"]} is passed with {s["marks"]} marks.")