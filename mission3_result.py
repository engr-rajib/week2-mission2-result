
"""This program collects student names and marks,
then calculates total marks and the highest mark."""

total_student = int(input("Enter number of Total Student: "))

total_number = 0
highest_number = -1

name_list = []
mark_list = []

for i in range(total_student):

    name = input("Student's Name: ")
    name_list.append(name)

    while True:
        marks = int(input("Marks Obtained: "))

        if marks < 0 or marks > 100:
            print("Invalid Marks! Enter marks between 0 and 100.")
        else:
            mark_list.append(marks)
            break

i = 0
highest_person = 0
for marks in mark_list:
    total_number += marks

    if marks > highest_number:
        highest_number = marks
        highest_person = i
    i += 1

print(f"Student_Name Marks_Obtained Grade GPA")
print("--------------------------------------------------")
for x in range(total_student):
    name = name_list[x]
    marks = int(mark_list[x])
    grade = "x"
    gpa = 0.00
    if marks >= 80:
        grade, gpa = "A+", 5.00
    elif 70 <= marks < 80:
        grade, gpa = "A", 4.00
    elif 60 <= marks < 70:
        grade, gpa = "A-", 3.50
    elif 50 <= marks < 60:
        grade, gpa = "B", 3.00
    elif 40 <= marks < 50:
        grade, gpa = "C", 2.00
    elif 33 <= marks < 40:
        grade, gpa = "D", 1.00
    else:
        grade, gpa = "F", 0.00

    print(f"{name:<10} {marks:^15} {grade:<5} {gpa:.2f}")
print("--------------------------------------------------")

print(
    f"Total Marks: {total_number} and {name_list[highest_person]} got Highest Mark: {highest_number}")
