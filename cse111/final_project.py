"""
Student Examination Management and Ranking System

Author: Abdulsalam Akorede

Purpose:
This program helps teachers manage student examination records.
It allows teachers to enter student scores, calculate totals and
averages, determine pass or fail status, rank students by performance,
and store records in a CSV file for future use.

Creativity:
In addition to calculating examination results, this program can
search for student records, edit existing records, rank students
automatically, and generate a detailed examination report with class
statistics.
"""

import csv
import os


def calculate_total(scores):
    """
    Calculate and return the total score
    from a list of subject scores.
    """
    total = sum(scores)
    return total


def calculate_average(total, num_subjects):
    """
    Calculate and return the average score.
    """
    average = round(total / num_subjects, 2)
    return average


def determine_status(average, pass_mark=50):
    """
    Determine whether a student passed or failed.
    """
    if average >= pass_mark:
        return "Pass"
    else:
        return "Fail"
    
    
def rank_students(students):
    """
    Sort students by total score in descending order
    and assign positions.
    """
    ranked_students = sorted(students,key=lambda student:  float(student["Total"]),reverse=True)

    for position, student in enumerate(ranked_students, start=1):
        student["Position"] = position
    return ranked_students

def load_student_data(filename):
    """
    Load student records from a CSV file.

    Parameters:
        filename (str): CSV file name

    Returns:
        list: student records
    """
    students = []

    if not os.path.exists(filename):
        return students

    with open(filename, "r", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            students.append(row)

    return students

def save_student_data(filename, students, subjects):
    """
    Save student records to a CSV file.
    """

    fieldnames = (
        ["Name"]
        + subjects
        + ["Total", "Average", "Status", "Position"]
    )

    with open(filename, "w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()

        for student in students:
            writer.writerow(student)

def add_student(students, subjects):
    """
    Add a student's examination record.
    """
    name = input("Enter student name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    scores = []

    for subject in subjects:
        while True:
            try:
                score = float(input(f"Enter {subject} score (0-100): "))
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Score must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = calculate_total(scores)
    average = calculate_average(total, len(subjects))
    status = determine_status(average)

    student = {
        "Name": name,
        "Total": total,
        "Average": average,
        "Status": status,
        "Position": 0
    }

    for subject, score in zip(subjects, scores):
        student[subject] = score

    students.append(student)

    print(f"\n{name}'s record added successfully.")

    return students
    

def search_student(students, name):
    """
    Search for a student by name.

    Parameters:
        students (list): list of student records
        name (str): student name to search

    Returns:
        dict or None
    """

    name = name.lower().strip()

    for student in students:
        if student["Name"].lower() == name:
            return student

    return None

def edit_student(students, subjects):
    """
    Edit an existing student record.
    """

    name = input("Enter student name to edit: ")

    student = search_student(students, name)

    if not student:
        print("Student not found.")
        return students
    
    print(f"Editing record for {student['Name']}.")
    scores = []

    for subject in subjects:
        while True:
            try:
                score = float(input(f"Enter {subject} score (0-100): "))
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Score must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = calculate_total(scores)
    average = calculate_average(total, len(subjects))
    status = determine_status(average)

    student["Total"] = total
    student["Average"] = average
    student["Status"] = status

    for subject, score in zip(subjects, scores):
        student[subject] = score

    print(f"\n{name}'s record updated successfully.")

    return students

def calculate_class_average(students):
    """
    Calculate the class average.
    """
    if len(students) == 0:
        return 0

    total_average = 0

    for student in students:
        total_average += float(student["Average"])
    return round(total_average / len(students), 2)

def generate_report(students):
    """
    Generate and display the examination report.
    """

    if len(students) == 0:
        print("No student records available.")
        return

    students = rank_students(students)

    class_average = calculate_class_average(students)

    highest_scorer = students[0]
    lowest_scorer = students[-1]

    print("\n" + "=" * 60)
    print("      STUDENT EXAMINATION REPORT")
    print("=" * 60)

    print(
        f"{'Pos':<5}"
        f"{'Name':<20}"
        f"{'Total':<10}"
        f"{'Average':<10}"
        f"{'Status':<10}"
    )

    print("-" * 60)

    for student in students:
        print(
            f"{student['Position']:<5}"
            f"{student['Name']:<20}"
            f"{student['Total']:<10}"
            f"{student['Average']:<10}"
            f"{student['Status']:<10}"
        )

    print("-" * 60)
    
    passed = sum(
        1 for student in students
        if student["Status"] == "Pass")

    failed = len(students) - passed

    print("-" * 60)
    print(f"Passed Students: {passed}")
    print(f"Failed Students: {failed}")
    print(f"Class Average: {class_average}")

    print(
        f"Highest Scorer: "
        f"{highest_scorer['Name']} "
        f"({highest_scorer['Total']})"
    )

    print(
        f"Lowest Scorer: "
        f"{lowest_scorer['Name']} "
        f"({lowest_scorer['Total']})"
    )

    print("=" * 60)



def display_menu():
    """
    Display the main menu and return the user's choice.
    """
    print("\n" + "=" * 40)
    print(" STUDENT EXAMINATION MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student Scores")
    print("2. Search Student")
    print("3. Edit Student Record")
    print("4. Generate Report")
    print("5. Save Records")
    print("6. Exit")
    print("=" * 40)

    while True:
        try:
            choice = int(input("Enter your choice (1-6): "))

            if 1 <= choice <= 6:
                return choice

            print("Please enter a number between 1 and 6.")

        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    """
    Main program function.
    """

    filename = "students.csv"

    subjects = [
        "Math",
        "English",
        "Science",
        "Social Studies"
    ]

    students = load_student_data(filename)

    while True:

        choice = display_menu()

        if choice == 1:
            students = add_student(students, subjects)

        elif choice == 2:
            name = input("Enter student name: ")

            student = search_student(students, name)

            if student:
                print(student)
            else:
                print("Student not found.")

        elif choice == 3:
            students = edit_student(
                students,
                subjects
            )

        elif choice == 4:
            generate_report(students)

        elif choice == 5:
            save_student_data(
                filename,
                students,
                subjects
            )

            print("Records saved successfully.")

        elif choice == 6:

            save_student_data(
                filename,
                students,
                subjects
            )

            print("Goodbye.")
            break

if __name__ == "__main__":
    main()