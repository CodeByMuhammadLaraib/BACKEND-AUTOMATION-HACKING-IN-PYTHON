# LIST COMPREHENSION

users = ["laraib", "admin", "amna", "root", "ali"]

user = [i for i in users if len(i) > 4]
print(user)