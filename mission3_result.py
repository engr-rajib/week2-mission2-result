
"""This program collects student names and marks,
then calculates total marks and the highest mark."""

total_student = int(input("Enter number of Total Student: "))

if total_student > 0:
    total_number = 0
    highest_number = -1
    lowest_number = 100

    name_list = []
    mark_list = []
    passed_student = 0
    failed_student = 0
    gpa5_student = 0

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

        if marks < lowest_number:
            lowest_number = marks

        if marks >= 33:
            passed_student += 1
        else:
            failed_student += 1

        if marks >= 80:
            gpa5_student += 1
    print("--------------------------------------------------")
    print("         :: Student Result Sheet ::")
    print("--------------------------------------------------")
    print()
    print("--------------------------------------------------")
    print("         :: Details Result ::")
    print("--------------------------------------------------")
    print("| Student_Name | Marks_Obtained | Grade | GPA |")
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

        print(f"| {name:<10} | {marks:^15} | {grade:<5} | {gpa:.2f} |")
    print("--------------------------------------------------")

    print()
    print("--------------------------------------------------")
    print("         :: Summary Result ::")
    print("--------------------------------------------------")
    print(f"Total Student: {total_student}")
    print(f"Average Marks: {total_number/total_student:.2f}")
    print(f"Number fo Passed Student: {passed_student}")
    print(f"Number fo Failed Student: {failed_student}")
    print(f"Number of students that got GPA 5: {gpa5_student}")

    # Code for getting name of students who obtained Highest Mark
    i = 0
    highest_person = []
    for mark in mark_list:
        if mark == highest_number:
            name = name_list[i]
            highest_person.append(name)
        i += 1
    print(f"Highest Mark: {highest_number}")
    print(f"Highest Mark Obtained by: {highest_person}")

    # Code for getting name of students who obtained Lowest Mark
    i = 0
    lowest_person = []
    for mark in mark_list:
        if mark == lowest_number:
            name = name_list[i]
            lowest_person.append(name)
        i += 1

    print(f"Lowest Mark: {lowest_number}")
    print(f"Lowest Mark Obtained by: {lowest_person}")
else:
    print("Student number must be more than 0. Try again with valid number.")
