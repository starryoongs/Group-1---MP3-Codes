import math

students = []

def set_weights():
    print("\n=== SET GRADING WEIGHTS (Must total 100%) ===")

    while True:
        try:
            attendance = float(input("Attendance weight: "))
            assignments = float(input("Assignments weight: "))
            quizzes = float(input("Quizzes weight: "))
            exams = float(input("Exams weight: "))

            total = attendance + assignments + quizzes + exams

            if total != 100:
                print("ERROR: Weights must total 100%. Try again.\n")
            else:
                return attendance, assignments, quizzes, exams

        except ValueError:
            print("ERROR: Please enter valid numbers.\n")

attendance_weight, assignment_weight, quiz_weight, exam_weight = set_weights()

def calculate_final(attendance, assignments, quizzes, exams):
    return (
        attendance * (attendance_weight / 100) +
        assignments * (assignment_weight / 100) +
        quizzes * (quiz_weight / 100) +
        exams * (exam_weight / 100)
    )

def get_letter_grade(final):
    if final >= 90:
        return "A"
    elif final >= 80:
        return "B"
    elif final >= 70:
        return "C"
    elif final >= 60:
        return "D"
    else:
        return "F"

def get_grade(prompt):
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            else:
                print("ERROR: Grade must be 0 to 100 only.")
        except ValueError:
            print("ERROR: Please enter a number.")

def add_student():
    name = input("\nEnter student name: ")

    attendance = get_grade("Enter Attendance Grade: ")
    assignments = get_grade("Enter Assignments Grade: ")
    quizzes = get_grade("Enter Quizzes Grade: ")
    exams = get_grade("Enter Exams Grade: ")

    final = calculate_final(attendance, assignments, quizzes, exams)
    letter = get_letter_grade(final)

    students.append({
        "name": name,
        "attendance": attendance,
        "assignments": assignments,
        "quizzes": quizzes,
        "exams": exams,
        "final": final,
        "letter": letter
    })

    print("\nStudent added successfully!")

def view_reports():
    if not students:
        print("\nNo students available.")
        return

    print("\n========= STUDENT REPORTS =========")

    for s in students:
        print("\n==============================")
        print("REPORT CARD")
        print("==============================")
        print("Name:", s["name"])
        print("Attendance :", s["attendance"])
        print("Assignments:", s["assignments"])
        print("Quizzes    :", s["quizzes"])
        print("Exams      :", s["exams"])
        print("Final Grade: {:.2f}".format(s["final"]))
        print("Letter Grade:", s["letter"])
        print("==============================")

def view_statistics():
    if not students:
        print("\nNo data available.")
        return

    a = b = c = d = f = 0
    final_grades = []

    for s in students:
        final_grades.append(s["final"])

        if s["letter"] == "A":
            a += 1
        elif s["letter"] == "B":
            b += 1
        elif s["letter"] == "C":
            c += 1
        elif s["letter"] == "D":
            d += 1
        else:
            f += 1

    print("\n========= GRADE DISTRIBUTION =========")
    print("A:", a)
    print("B:", b)
    print("C:", c)
    print("D:", d)
    print("F:", f)

    print("\n========= CLASS STATISTICS =========")
    print("Class Average:", round(math.fsum(final_grades) / len(final_grades), 2))
    print("Highest Grade:", max(final_grades))
    print("Lowest Grade :", min(final_grades))

while True:
    print("\n========== GRADEBOOK MENU ==========")
    print("1. Add Student")
    print("2. View Student Reports")
    print("3. View Grade Statistics")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_reports()
    elif choice == "3":
        view_statistics()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Please try again.")