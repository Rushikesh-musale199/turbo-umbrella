
from collections import deque

students = {}
roll_numbers = set()
admission_queue = deque()


def add_student():
    roll = input("Enter roll number: ")

    if roll in roll_numbers:
        print("Roll number already exists!")
        return

    name = input("Enter student name: ")
    marks = []

    for i in range(3):
        mark = float(input(f"Enter subject {i+1} marks: "))
        marks.append(mark)

    students[roll] = {
        "name": name,
        "marks": marks
    }

    roll_numbers.add(roll)
    print("Student added successfully!")


def display_students():
    for roll, data in students.items():
        print(roll, data)


def search_student():
    roll = input("Enter roll number: ")

    if roll in students:
        print(students[roll])
    else:
        print("Student not found!")


def calculate_result():
    roll = input("Enter roll number: ")

    if roll not in students:
        print("Student not found!")
        return

    marks = students[roll]["marks"]
    percentage = sum(marks) / len(marks)

    print("Percentage:", percentage)

    if all(mark >= 35 for mark in marks):
        print("Result: PASS")
    else:
        print("Result: FAIL")


def update_marks():
    roll = input("Enter roll number: ")

    if roll not in students:
        print("Student not found!")
        return

    subject = int(input("Enter subject number (1-3): "))

    if subject < 1 or subject > 3:
        print("Invalid subject number!")
        return

    mark = float(input("Enter new marks: "))
    students[roll]["marks"][subject - 1] = mark

    print("Marks updated!")


def delete_student():
    roll = input("Enter roll number: ")

    if roll in students:
        del students[roll]
        roll_numbers.remove(roll)
        print("Student deleted!")
    else:
        print("Student not found!")


while True:
    print("""
    1. Add Student
    2. Display Students
    3. Search Student
    4. Calculate Result
    5. Update Marks
    6. Delete Student
    7. Exit
    """)

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        calculate_result()
    elif choice == "5":
        update_marks()
    elif choice == "6":
        delete_student()
    elif choice == "7":
        break
    else:
        print("Invalid choice!")
