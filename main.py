"""Console-based student management system using Python and SQLite."""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("students.db")


def connect():
    """Open the local database and ensure the students table exists."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute(
        """CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_no TEXT NOT NULL UNIQUE,
            course TEXT NOT NULL,
            semester TEXT NOT NULL,
            email TEXT NOT NULL
        )"""
    )
    return connection


def add_student():
    name = input("Student name: ").strip()
    roll_no = input("Roll number: ").strip()
    course = input("Course: ").strip()
    semester = input("Semester: ").strip()
    email = input("Email: ").strip()

    if not all((name, roll_no, course, semester, email)):
        print("All fields are required.")
        return

    try:
        with connect() as connection:
            connection.execute(
                "INSERT INTO students (name, roll_no, course, semester, email) "
                "VALUES (?, ?, ?, ?, ?)",
                (name, roll_no, course, semester, email),
            )
        print("Student added successfully.")
    except sqlite3.IntegrityError:
        print("That roll number already exists. Please use a unique roll number.")


def list_students():
    with connect() as connection:
        students = connection.execute(
            "SELECT * FROM students ORDER BY roll_no COLLATE NOCASE"
        ).fetchall()

    if not students:
        print("No student records found.")
        return

    print("\nID | Roll No | Name | Course | Semester | Email")
    print("-" * 76)
    for student in students:
        print(
            f"{student['id']} | {student['roll_no']} | {student['name']} | "
            f"{student['course']} | {student['semester']} | {student['email']}"
        )


def search_student():
    query = input("Enter a name or roll number to search: ").strip()
    if not query:
        print("Search text cannot be empty.")
        return

    with connect() as connection:
        students = connection.execute(
            "SELECT * FROM students "
            "WHERE name LIKE ? OR roll_no LIKE ? ORDER BY name COLLATE NOCASE",
            (f"%{query}%", f"%{query}%"),
        ).fetchall()

    if not students:
        print("No matching students found.")
        return

    for student in students:
        print(
            f"{student['roll_no']}: {student['name']} | {student['course']} | "
            f"Semester {student['semester']} | {student['email']}"
        )


def update_student():
    roll_no = input("Enter the roll number of the student to update: ").strip()
    if not roll_no:
        print("Roll number cannot be empty.")
        return

    fields = {"1": "name", "2": "course", "3": "semester", "4": "email"}
    print("1. Name  2. Course  3. Semester  4. Email")
    choice = input("Choose the field to update: ").strip()
    column = fields.get(choice)
    if column is None:
        print("Invalid field selection.")
        return

    value = input("Enter the new value: ").strip()
    if not value:
        print("The new value cannot be empty.")
        return

    with connect() as connection:
        result = connection.execute(
            f"UPDATE students SET {column} = ? WHERE roll_no = ?", (value, roll_no)
        )

    if result.rowcount:
        print("Student record updated successfully.")
    else:
        print("No student found with that roll number.")


def delete_student():
    roll_no = input("Enter the roll number of the student to delete: ").strip()
    if not roll_no:
        print("Roll number cannot be empty.")
        return

    confirmation = input(f"Delete student {roll_no}? (y/N): ").strip().lower()
    if confirmation != "y":
        print("Delete cancelled.")
        return

    with connect() as connection:
        result = connection.execute(
            "DELETE FROM students WHERE roll_no = ?", (roll_no,)
        )

    if result.rowcount:
        print("Student record deleted successfully.")
    else:
        print("No student found with that roll number.")


def main():
    actions = {
        "1": add_student,
        "2": list_students,
        "3": search_student,
        "4": update_student,
        "5": delete_student,
    }

    while True:
        print(
            "\n=== Student Management System ===\n"
            "1. Add student\n"
            "2. View all students\n"
            "3. Search students\n"
            "4. Update student\n"
            "5. Delete student\n"
            "6. Exit"
        )
        choice = input("Choose an option (1-6): ").strip()

        if choice == "6":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print("Please choose a valid option from 1 to 6.")
        else:
            action()


if __name__ == "__main__":
    main()
