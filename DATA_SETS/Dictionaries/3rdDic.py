names = ["admin", "user", "root", "guest"]

userType = {name : "priveleged" if name in ["admin", "root"] else "normal" for name in names}
print(userType, indent = 4)