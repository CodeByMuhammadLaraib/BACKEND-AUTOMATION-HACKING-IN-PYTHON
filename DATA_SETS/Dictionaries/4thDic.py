students = [
    {"id": 1, "marks": 85},
    {"id": 2, "marks": 42},
    {"id": 3, "marks": 90}
]

Results = {result["id"] : "pass" if result["marks"] >= 50 else "Fail" for result in students}
print(Results)