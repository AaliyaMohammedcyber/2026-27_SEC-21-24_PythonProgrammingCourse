student_name = input("Enter the student name: ")
roll_no = int(input("Enter your roll no: "))
subjects = input("Enter your subject: ")

'''
for subject in subjects:
    m1 = int(input(f"Enter Your {subject} Mid 1 marks: "))
    m2 = int(input(f"Enter Your {subject} Mid 2 marks: "))
'''

submark1 = int(input("Enter Your 1st mid Subject marks (out of 20): "))
while submark1 > 20 or submark1 < 0:
    submark1 = int(input("Invalid! Enter marks out of 20: "))

submark2 = int(input("Enter Your 2nd mid Subject marks (out of 20): "))
while submark2 > 20 or submark2 < 0:
    submark2 = int(input("Invalid! Enter marks out of 20: "))

objmar1 = int(input("Enter Your 1st mid objective marks (out of 20): "))
while objmar1 > 20 or objmar1 < 0:
    objmar1 = int(input("Invalid! Enter marks out of 20: "))

objmar2 = int(input("Enter Your 2nd mid objective marks (out of 20): "))
while objmar2 > 20 or objmar2 < 0:
    objmar2 = int(input("Invalid! Enter marks out of 20: "))

ablmark1 = int(input("Enter your 1st Mid activity marks (out of 10): "))
while ablmark1 > 10 or ablmark1 < 0:
    ablmark1 = int(input("Invalid! Enter marks out of 10: "))

ablmark2 = int(input("Enter your 2nd mid activity marks (out of 10): "))
while ablmark2 > 10 or ablmark2 < 0:
    ablmark2 = int(input("Invalid! Enter marks out of 10: "))

final_marks1 = submark1 + objmar1 + ablmark1
final_marks2 = submark2 + objmar2 + ablmark2

subject_internal_marks = (max(final_marks1, final_marks2) * 0.8) + min(final_marks1, final_marks2)

print(f"\nStudent Name : {student_name}")
print(f"Roll Number  : {roll_no}")
print(f"Subject      : {subjects}")

print(f"\nTotal Internal Marks: {int(subject_internal_marks)}")

print("_____________________________________________________________________________________________")
print("| MID | SUBJECTIVE MARKS | OBJECTIVE MARKS | ACTIVITY MARKS | FINAL WEIGHTAGE |")
print("_____________________________________________________________________________________________")
print(f"|  1  |       {submark1:^3}       |       {objmar1:^3}      |       {ablmark1:^3}      |       {final_marks1:^3}       |")
print(f"|  2  |       {submark2:^3}       |       {objmar2:^3}      |       {ablmark2:^3}      |       {final_marks2:^3}       |")
print("_____________________________________________________________________________________________")