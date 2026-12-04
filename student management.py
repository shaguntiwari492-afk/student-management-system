students = {}


def get_grade(marks: float) -> str:
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


def add_student():
    roll_no = input("Enter Roll Number: ").strip()
    if roll_no in students:
        print("Student with this roll number already exists.")
        return

    name = input("Enter Student Name: ").strip()
    try:
        marks = float(input("Enter Marks (0-100): "))
        if not (0 <= marks <= 100):
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid input. Please enter numeric marks.")
        return

    students[roll_no] = {"name": name, "marks": marks}
    print("Student added successfully.")


def view_students():
    if not students:
        print("No student records found.")
        return

    print("\n--- All Students ---")
    for roll_no, info in students.items():
        grade = get_grade(info["marks"])
        print(f"Roll No: {roll_no} | Name: {info['name']} | Marks: {info['marks']} | Grade: {grade}")


def search_student():
    roll_no = input("Enter Roll Number to search: ").strip()
    info = students.get(roll_no)
    if not info:
        print("Student not found.")
        return

    grade = get_grade(info["marks"])
    print(f"Found -> Roll No: {roll_no} | Name: {info['name']} | Marks: {info['marks']} | Grade: {grade}")


def update_marks():
    roll_no = input("Enter Roll Number to update marks: ").strip()
    if roll_no not in students:
        print("Student not found.")
        return

    try:
        new_marks = float(input("Enter new Marks (0-100): "))
        if not (0 <= new_marks <= 100):
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid input. Please enter numeric marks.")
        return

    students[roll_no]["marks"] = new_marks
    print("Marks updated successfully.")


def delete_student():
    roll_no = input("Enter Roll Number to delete: ").strip()
    if students.pop(roll_no, None) is not None:
        print("Student deleted successfully.")
    else:
        print("Student not found.")


def calculate_average():
    if not students:
        print("No student records available to calculate average.")
        return

    avg = sum(info["marks"] for info in students.values()) / len(students)
    print(f"Average Marks: {avg:.2f}")


def find_topper():
    if not students:
        print("No student records available.")
        return

    top_roll, top_info = max(students.items(), key=lambda item: item[1]["marks"])
    print(f"Topper -> Roll No: {top_roll} | Name: {top_info['name']} | Marks: {top_info['marks']}")


def assign_grades():
    if not students:
        print("No student records available.")
        return

    print("\n--- Student Grades ---")
    for roll_no, info in students.items():
        grade = get_grade(info["marks"])
        print(f"Roll No: {roll_no} | Name: {info['name']} | Marks: {info['marks']} | Grade: {grade}")


def sort_students_by_marks():
    if not students:
        print("No student records available.")
        return

    sorted_list = sorted(students.items(), key=lambda item: item[1]["marks"], reverse=True)
    print("\n--- Students Sorted by Marks (High to Low) ---")
    for rank, (roll_no, info) in enumerate(sorted_list, start=1):
        print(f"{rank}. Roll No: {roll_no} | Name: {info['name']} | Marks: {info['marks']}")


def main():
    while True:
        print("\n====== Student Management System ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Calculate Average")
        print("7. Find Topper")
        print("8. Assign Grades")
        print("9. Sort Students by Marks")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            calculate_average()
        elif choice == "7":
            find_topper()
        elif choice == "8":
            assign_grades()
        elif choice == "9":
            sort_students_by_marks()
        elif choice == "0":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please select an option from 0 to 9.")


if  __name__ == "__main__":
    main()
