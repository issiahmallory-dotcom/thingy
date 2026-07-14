A = range(90, 100)
B = range(70, 80)
C = range(60, 70)
D = range(50, 60)
F = range(0, 50)
grade = input("Enter your grade: ")
if int(grade) in A:
    print("Your grade is A")
elif int(grade) in B:
    print("Your grade is B")
elif int(grade) in C: 
    print("Your grade is C")
elif int(grade) in D:
    print("Your grade is D")
elif int(grade) in F:
    print("Your grade is F")