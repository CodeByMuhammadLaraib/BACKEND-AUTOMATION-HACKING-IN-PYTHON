student = {
    "name": "Ali",
    "marks": 85,
    "grade": "A"
}
print(student["marks"])

student["status"] = "pass"

for key, value in student.items():
    print(f"{key} : {value}")