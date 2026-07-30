print('============== Kaneez Fatima Foundation ==============')

students = []

for i in range(3):
    student_name = input("Enter your name: ")
    roll_number = input("Enter your roll number: ")

    math_marks = int(input("Enter your marks in mathematics: "))
    English_marks = int(input("Enter your marks in English: "))
    computer_marks = int(input("Enter your marks in computer: "))

    total_marks = math_marks + English_marks + computer_marks
    print("Total Marks:", total_marks)

    Grand_total = 300
    percentage = (total_marks / Grand_total) * 100
    print("Percentage:", percentage)

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    elif percentage >= 40:
        grade = "E"
    else:
        grade = "F"

    print("Grade:", grade)

    if percentage >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print("Result:", result)

    student = {
        "student_name": student_name,
        "roll_number": roll_number,
        "math_marks": math_marks,
        "English_marks": English_marks,
        "computer_marks": computer_marks,
        "total_marks": total_marks,
        "percentage": percentage,
        "grade": grade,
        "result": result
    }

    students.append(student)

# ================= Search Student =================

search_roll_number = input("Enter roll number to search: ")
found = False

for student in students:
    if student["roll_number"] == search_roll_number:
        print("\n===== Student Found =====")
        print("Name:", student["student_name"])
        print("Roll Number:", student["roll_number"])
        print("Math Marks:", student["math_marks"])
        print("English Marks:", student["English_marks"])
        print("Computer Marks:", student["computer_marks"])
        print("Total Marks:", student["total_marks"])
        print("Percentage:", student["percentage"])
        print("Grade:", student["grade"])
        print("Result:", student["result"])
        found = True
        break

if found == False:
    print("Student not found.")

# ================= Update Student =================

update_roll_number = input("Enter roll number to update: ")

for student in students:
    if student["roll_number"] == update_roll_number:

        student["math_marks"] = int(input("Enter new math marks: "))
        student["English_marks"] = int(input("Enter new English marks: "))
        student["computer_marks"] = int(input("Enter new computer marks: "))

        # Recalculate
        student["total_marks"] = (
            student["math_marks"]
            + student["English_marks"]
            + student["computer_marks"]
        )

        student["percentage"] = (student["total_marks"] / Grand_total) * 100

        if student["percentage"] >= 90:
            student["grade"] = "A+"
        elif student["percentage"] >= 80:
            student["grade"] = "A"
        elif student["percentage"] >= 70:
            student["grade"] = "B"
        elif student["percentage"] >= 60:
            student["grade"] = "C"
        elif student["percentage"] >= 50:
            student["grade"] = "D"
        elif student["percentage"] >= 40:
            student["grade"] = "E"
        else:
            student["grade"] = "F"

        if student["percentage"] >= 40:
            student["result"] = "Pass"
        else:
            student["result"] = "Fail"

        print("Student record updated successfully.")
        break

# ================= Display All Students =================

print("\n===== All Students =====")

for student in students:
    print("Name:", student["student_name"])
    print("Roll Number:", student["roll_number"])
    print("Math Marks:", student["math_marks"])
    print("English Marks:", student["English_marks"])
    print("Computer Marks:", student["computer_marks"])
    print("Total Marks:", student["total_marks"])
    print("Percentage:", student["percentage"])
    print("Grade:", student["grade"])
    print("Result:", student["result"])
    print("-" * 40)
