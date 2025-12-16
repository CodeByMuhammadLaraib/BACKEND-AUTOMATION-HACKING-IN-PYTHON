data = [
    [10, 20, 30],
    [40, 50],
    [60]
]

flat = [num for row in data for num in row]
print(flat)