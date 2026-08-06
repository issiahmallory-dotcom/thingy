def SayHello():
    name = input("What is your name? ")
    print("Hello, " + name + "!")

def PrintName():
    age = 30
    print("Age: " + str(age))         

def Add(num1, num2):
    return num1 + num2


PrintName()
print(Add(5, 5))
