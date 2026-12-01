import json
import os

DATA_FILE = os.path.join("data", "students.json")


def load_data():
    """Load student records from the JSON file."""
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Data file is damaged. Starting with an empty list.")
        return []


def save_data(students):
    """Save all student records permanently."""
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)
    print("Records saved successfully.")


def find_student(students, roll_no):
    for student in students:
        if student["roll_no"] == roll_no:
            return student
    return None


def add_student(students):
    roll_no = input("Enter roll number: ").strip()
    if not roll_no:
        print("Roll number cannot be empty.")
        return
    if find_student(students, roll_no):
        print("This roll number already exists.")
        return

    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    try:
        marks = []
        for subject in ["Subject 1", "Subject 2", "Subject 3"]:
            mark = float(input(f"Enter marks for {subject} (0-100): "))
            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
                return
            marks.append(mark)

        attendance = float(input("Enter attendance percentage (0-100): "))
        if attendance < 0 or attendance > 100:
            print("Attendance must be between 0 and 100.")
            return
    except ValueError:
        print("Please enter numbers only for marks and attendance.")
        return

    students.append({
        "roll_no": roll_no,
        "name": name,
        "marks": marks,
        "attendance": attendance
    })
    save_data(students)
    print("Student added successfully.")


def search_student(students):
    roll_no = input("Enter roll number to search: ").strip()
    student = find_student(students, roll_no)
    if student:
        display_student(student)
    else:
        print("Student record not found.")


def update_student(students):
    roll_no = input("Enter roll number to update: ").strip()
    student = find_student(students, roll_no)
    if not student:
        print("Student record not found.")
        return

    new_name = input(f"Enter new name [{student['name']}]: ").strip()
    if new_name:
        student["name"] = new_name

    print("Enter three new marks.")
    try:
        new_marks = []
        for i in range(3):
            mark = float(input(f"Subject {i + 1}: "))
            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
                return
            new_marks.append(mark)

        attendance = float(input("Enter new attendance percentage: "))
        if attendance < 0 or attendance > 100:
            print("Attendance must be between 0 and 100.")
            return
    except ValueError:
        print("Please enter valid numbers.")
        return

    student["marks"] = new_marks
    student["attendance"] = attendance
    save_data(students)
    print("Student record updated.")


def delete_student(students):
    roll_no = input("Enter roll number to delete: ").strip()
    student = find_student(students, roll_no)
    if student:
        students.remove(student)
        save_data(students)
        print("Student record deleted.")
    else:
        print("Student record not found.")


def calculate_average(marks):
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def display_student(student):
    average = calculate_average(student["marks"])
    grade = calculate_grade(average)
    print("\n----- STUDENT DETAILS -----")
    print("Roll number :", student["roll_no"])
    print("Name        :", student["name"])
    print("Marks       :", student["marks"])
    print("Average     :", round(average, 2))
    print("Grade       :", grade)
    print("Attendance  :", student["attendance"], "%")
    print("---------------------------")


def generate_report(students):
    if not students:
        print("No student records available.")
        return

    os.makedirs("reports", exist_ok=True)
    report_file = os.path.join("reports", "student_report.txt")
    with open(report_file, "w") as file:
        file.write("STUDENT ACADEMIC REPORT\n")
        file.write("=======================\n\n")
        for student in sorted(students, key=lambda item: item["roll_no"]):
            average = calculate_average(student["marks"])
            grade = calculate_grade(average)
            file.write(f"Roll Number: {student['roll_no']}\n")
            file.write(f"Name: {student['name']}\n")
            file.write(f"Marks: {student['marks']}\n")
            file.write(f"Average: {average:.2f}\n")
            file.write(f"Grade: {grade}\n")
            file.write(f"Attendance: {student['attendance']}%\n")
            file.write("-----------------------\n")
    print("Report generated in reports/student_report.txt")


def show_all_students(students):
    if not students:
        print("No student records available.")
        return
    for student in students:
        display_student(student)


def main():
    students = load_data()

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. Search student")
        print("3. Update student")
        print("4. Delete student")
        print("5. Show all students")
        print("6. Generate report")
        print("7. Save records")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            search_student(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            show_all_students(students)
        elif choice == "6":
            generate_report(students)
        elif choice == "7":
            save_data(students)
        elif choice == "8":
            save_data(students)
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice. Please select 1 to 8.")


if __name__ == "__main__":
    main()
