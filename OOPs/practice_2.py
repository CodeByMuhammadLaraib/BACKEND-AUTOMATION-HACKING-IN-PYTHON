class Student:
    CollegeName = "ABCD College"
    Class = "10th"
    Section = "A"

    def __init__(self, name, email, phoneNumber):
        self.name = name
        self.email = email
        self.phoneNumber = phoneNumber


s1 = Student("Laraib", "muhammadlaraib2762@gmail.com", "03104584039" )
print(f"Name: {s1.name}\nEmail: {s1.email}\nPhone Number: {s1.phoneNumber}\nClass: {s1.Class}\nSection: {s1.Section}")