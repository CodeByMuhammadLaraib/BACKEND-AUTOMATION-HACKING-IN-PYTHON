"""📌 "User Manager" (Pure list logic)

➡ Add user
➡ Remove user
➡ Search user
➡ Show all users"""


users = ["LARAIB", "AMNA"]

print("USER MANAGER")

print("1. Add User\n2. Remove User\n3. Search User\n4. Show All Users")
Choice = int(input("Enter User Number (1 to 4):"))

if Choice == 1:
    userName = input("Enter user name:")

    if userName.upper() in users:
        print("This user is already exists.")
    else:
        users.append(userName.upper())
        print(f"User Add Successfully {userName.upper()}")


elif Choice == 2:
    userName = input("Enter User Name:")

    if userName.upper() not in users:
        print("User not exists.")
    else:
        print(userName.upper())
        users.remove(userName.upper())
        print(f"User Delete Successfully")


elif Choice == 3:
    userName = input("Enter User Name:")
    
    if userName.upper() in users:
        print("User Exists")
    else:
        print("User NotFound !")


elif Choice == 4:
    for user in users:
        print(user)

else:
    print("Invalid Choice")