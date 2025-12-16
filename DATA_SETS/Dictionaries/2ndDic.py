numbers = [10, 20, 30]

pairs = {x: x*x for x in numbers if x % 2 == 0}
print(pairs)