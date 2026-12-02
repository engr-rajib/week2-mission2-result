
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

for i in range(total_student):
    name = name_list[i]
    marks = mark_list[i]
    grade = "x"
    gpa = 0.00
    if marks >= 80:
        grade = "A+"
        gpa = 5.00
    elif marks >= 70 or marks < 79:
        grade = "A"
        gpa = 4.00
    elif marks >= 60 or marks < 69:
        grade = "A-"
        gpa = 3.50
    elif marks >= 50 or marks < 59:
        grade = "B"
        gpa = 3.00
    elif marks >= 40 or marks < 49:
        grade = "C"
        gpa = 2.00
    elif marks >= 33 or marks < 39:
        grade = "D"
        gpa = 1.00
    elif marks >= 0 or marks < 33:
        grade = "F"
        gpa = 0.00

    print(f"{name:<10} {marks:>3} {grade:<2} {gpa:.2f}")

print(
    f"Total Marks: {total_number} and {name_list[highest_person]} got Highest Mark: {highest_number}")
