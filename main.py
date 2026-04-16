import sqlite3


def connect_db():
    return sqlite3.connect("students.db")

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        course TEXT
    )
    """)

    conn.commit()
    conn.close()


def add_student():
    try:
        name = input("Enter Name: ").strip()
        age = int(input("Enter Age: "))
        course = input("Enter Course: ").strip()

        if name == "" or course == "":
            print("❌ Name and Course cannot be empty.")
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
            (name, age, course)
        )

        conn.commit()
        conn.close()

        print(" Student added successfully!")

    except ValueError:
        print("Age must be a number.")

def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    conn.close()

    if not records:
        print("No records found.")
    else:
        print("\n--- Student List ---")
        for row in records:
            print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Course: {row[3]}")

def search_student():
    name = input("Enter name to search: ").strip()

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name + '%',))
    records = cursor.fetchall()

    conn.close()

    if records:
        print("\n--- Search Results ---")
        for row in records:
            print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Course: {row[3]}")
    else:
        print("No student found.")


def update_student():
    try:
        student_id = int(input("Enter Student ID to update: "))

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
        record = cursor.fetchone()

        if not record:
            print("Student not found.")
            conn.close()
            return

        new_name = input("Enter new name: ").strip()
        new_age = int(input("Enter new age: "))
        new_course = input("Enter new course: ").strip()

        cursor.execute("""
        UPDATE students
        SET name=?, age=?, course=?
        WHERE id=?
        """, (new_name, new_age, new_course, student_id))

        conn.commit()
        conn.close()

        print("Student updated successfully!")

    except ValueError:
        print(" Invalid input.")

def delete_student():
    try:
        student_id = int(input("Enter Student ID to delete: "))

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
        conn.commit()

        if cursor.rowcount == 0:
            print(" Student not found.")
        else:
            print(" Student deleted successfully!")

        conn.close()

    except ValueError:
        print("Invalid input.")


def menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    create_table()
    menu()