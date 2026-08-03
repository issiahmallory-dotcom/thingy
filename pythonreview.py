# Python Programming Terms Review
# Name: ___________________
# Date: ___________________

print("=== Python OOP (Object-Oriented Programming) Review ===\n")

# --------------------------------------------------
# CLASS
# --------------------------------------------------
print("1. Class")

class Frog:
    # Constructor
    def __init__(self, name, age):
        self.name = name          # Public attribute
        self.__age = age          # Private attribute (Encapsulation)

    # Method to display frog information
    def introduce(self):
        print(f"Ribbit! My name is {self.name}.")

    # Method to display the private age (Abstraction)
    def show_age(self):
        print(f"I am {self.__age} years old.")

    # Method to change the private age
    def update_age(self, new_age):
        self.__age = new_age

print("The Frog class has been created.\n")

# --------------------------------------------------
# OBJECT
# --------------------------------------------------
print("2. Object")

frog1 = Frog("Freddy", 2)
frog2 = Frog("Lily", 3)

print("Two Frog objects have been created.\n")

frog1.introduce()
frog2.introduce()
print()

# --------------------------------------------------
# ABSTRACTION
# --------------------------------------------------
print("3. Abstraction")

# The user doesn't need to know how the age is stored.
# They simply call a method.
frog1.show_age()

print("The show_age() method hides the details of how the data is stored.")
print()

# --------------------------------------------------
# ENCAPSULATION
# --------------------------------------------------
print("4. Encapsulation")

# Update the age using a method
frog1.update_age(3)

print("After updating the age:")
frog1.show_age()

print()

# The line below would cause an error because __age is private.
# print(frog1.__age)

print("The age is protected because it is a private attribute (__age).")
print()

print("=== End of Review ===")