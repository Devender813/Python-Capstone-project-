"""
Student Marks Management System
Concepts used: List, Dictionary, Functions
"""

students = {}  # {roll_no: {"name": str, "marks": {subject: int}}}


def get_int(prompt, low=None, high=None):
    """Keep asking until the user enters a valid integer in range."""
    while True:
        try:
            value = int(input(prompt))
            if (low is not None and value < low) or (high is not None and value > high):
                print(f"  Enter a number between {low} and {high}.")
                continue
            return value
        except ValueError:
            print("  Please enter a valid number.")


def add_student():
    roll = input("Roll number: ").strip()
    if not roll:
        print("  Roll number cannot be empty.")
        return
    if roll in students:
        print("  A student with this roll number already exists.")
        return
    name = input("Name: ").strip().title()
    students[roll] = {"name": name, "marks": {}}
    print(f"  Added {name}.")


def add_marks():
    roll = input("Roll number: ").strip()
    if roll not in students:
        print("  Student not found.")
        return
    subject = input("Subject: ").strip().title()
    marks = get_int("Marks (0-100): ", 0, 100)
    students[roll]["marks"][subject] = marks
    print(f"  Saved {subject}: {marks}")


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "F"


def student_summary(roll):
    data = students[roll]
    marks = list(data["marks"].values())
    if not marks:
        return None
    total = sum(marks)
    percentage = total / len(marks)
    return total, percentage, calculate_grade(percentage)


def view_student():
    roll = input("Roll number: ").strip()
    if roll not in students:
        print("  Student not found.")
        return
    data = students[roll]
    print(f"\n  {data['name']} (Roll {roll})")
    if not data["marks"]:
        print("  No marks added yet.")
        return
    for subject, mark in data["marks"].items():
        print(f"    {subject:<15} {mark}")
    total, percentage, grade = student_summary(roll)
    print(f"  Total: {total} | Percentage: {percentage:.2f}% | Grade: {grade}")


def view_all():
    if not students:
        print("  No students yet.")
        return
    print(f"\n  {'Roll':<8}{'Name':<20}{'Percentage':<12}{'Grade'}")
    for roll, data in students.items():
        summary = student_summary(roll)
        if summary:
            _, pct, grade = summary
            print(f"  {roll:<8}{data['name']:<20}{pct:<12.2f}{grade}")
        else:
            print(f"  {roll:<8}{data['name']:<20}{'-':<12}-")


def show_topper():
    ranked = [(roll, student_summary(roll)) for roll in students]
    ranked = [(roll, s) for roll, s in ranked if s]
    if not ranked:
        print("  No marks available yet.")
        return
    roll, (_, pct, grade) = max(ranked, key=lambda item: item[1][1])
    print(f"  Topper: {students[roll]['name']} with {pct:.2f}% (Grade {grade})")


def delete_student():
    roll = input("Roll number: ").strip()
    if students.pop(roll, None):
        print("  Student deleted.")
    else:
        print("  Student not found.")


def main():
    menu = {
        "1": ("Add student", add_student),
        "2": ("Add / update marks", add_marks),
        "3": ("View student report", view_student),
        "4": ("View all students", view_all),
        "5": ("Show topper", show_topper),
        "6": ("Delete student", delete_student),
    }
    while True:
        print("\n=== Student Marks Management System ===")
        for key, (label, _) in menu.items():
            print(f"{key}. {label}")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice in menu:
            menu[choice][1]()
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
