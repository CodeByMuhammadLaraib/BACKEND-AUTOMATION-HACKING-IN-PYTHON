import json


students = [
    {
        "name": "Ali",
        "marks": 85,
        "grade": "A"
    },
    {
        "name": "Amna",
        "marks": 78,
        "grade": "B"
    }
]

with open("students.json", "w") as f:
    json.dump(students, f, indent = 4)

with open("students.json", "r") as f:
    json.load(f)
    for student in students:
        for key, value in student.items():
            print(f"{key} : {value}")


student = {
    "name" : "Laraib",
    "marks" : 90,
    "grade" : "A+"
    }

with open("students.json", "w") as f:
    json.dump(student, f, indent = 4)

with open("students.json", "r") as f:
    json.load(f)

    for student in students:
        for key, value in student.items():
            print(f"{key} : {value}")