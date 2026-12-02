"""
Student Management System
A beginner-friendly Python + SQLite project.

Run:
    python student_management.py

The database (students.db) is created automatically in the same folder.
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("students.db")


def connect():
    return sqlite3.connect(DB_PATH)


def setup_database():
    with connect() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS students (
                roll_no INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                marks REAL NOT NULL CHECK (marks >= 0 AND marks <= 100)
            )
        """)


def add_student():
    try:
        roll = int(input("Roll number: "))
        name = input("Student name: ").strip()
        department = input("Department: ").strip()
        marks = float(input("Marks (0-100): "))

        if not name or not department:
            print("Name and department cannot be empty.")
            return
        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

        with connect() as con:
            con.execute(
                "INSERT INTO students (roll_no, name, department, marks) "
                "VALUES (?, ?, ?, ?)",
                (roll, name, department, marks),
            )
        print("Student added successfully.")
    except ValueError:
        print("Please enter a valid number.")
    except sqlite3.IntegrityError:
        print("That roll number already exists.")


def view_students():
    with connect() as con:
        rows = con.execute(
            "SELECT roll_no, name, department, marks FROM students ORDER BY roll_no"
        ).fetchall()

    if not rows:
        print("No student records yet.")
        return

    print("\n{:<10} {:<24} {:<18} {:>8}".format(
        "Roll No", "Name", "Department", "Marks"
    ))
    print("-" * 64)
    for roll, name, department, marks in rows:
        print("{:<10} {:<24} {:<18} {:>8.2f}".format(
            roll, name[:23], department[:17], marks
        ))


def search_student():
    try:
        roll = int(input("Roll number to search: "))
    except ValueError:
        print("Please enter a valid roll number.")
        return

    with connect() as con:
        row = con.execute(
            "SELECT roll_no, name, department, marks FROM students WHERE roll_no = ?",
            (roll,),
        ).fetchone()

    if row:
        print(f"Roll No: {row[0]} | Name: {row[1]} | "
              f"Department: {row[2]} | Marks: {row[3]:.2f}")
    else:
        print("Student not found.")


def update_marks():
    try:
        roll = int(input("Roll number: "))
        marks = float(input("New marks (0-100): "))
        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Please enter valid numbers.")
        return

    with connect() as con:
        cur = con.execute(
            "UPDATE students SET marks = ? WHERE roll_no = ?",
            (marks, roll),
        )

    print("Marks updated." if cur.rowcount else "Student not found.")


def delete_student():
    try:
        roll = int(input("Roll number to delete: "))
    except ValueError:
        print("Please enter a valid roll number.")
        return

    confirm = input(f"Delete student {roll}? (y/n): ").strip().lower()
    if confirm != "y":
        print("Deletion cancelled.")
        return

    with connect() as con:
        cur = con.execute("DELETE FROM students WHERE roll_no = ?", (roll,))

    print("Student deleted." if cur.rowcount else "Student not found.")


def main():
    setup_database()
    actions = {
        "1": add_student,
        "2": view_students,
        "3": search_student,
        "4": update_marks,
        "5": delete_student,
    }

    while True:
        print("\n=== STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update marks")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Choose (1-6): ").strip()
        if choice == "6":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please choose 1-6.")


if __name__ == "__main__":
    main()
