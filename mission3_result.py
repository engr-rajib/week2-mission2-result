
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

for marks in mark_list:
    total_number += marks

    if marks > highest_number:
        highest_number = marks

print(f"Total Marks: {total_number} and Highest Mark: {highest_number}")

