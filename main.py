import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")
conn.commit()

# ---------------- FUNCTIONS ---------------- #

def add_student():
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    cursor.execute("INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
                   (name, age, course))
    conn.commit()
    print("✅ Student added successfully!")

def view_students():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if len(records) == 0:
        print("⚠️ No records found.")
    else:
        print("\n--- Student List ---")
        for row in records:
            print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Course: {row[3]}")

def search_student():
    name = input("Enter name to search: ")
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name + '%',))
    records = cursor.fetchall()

    if records:
        print("\n--- Search Result ---")
        for row in records:
            print(row)
    else:
        print("❌ No student found.")

def update_student():
    try:
        student_id = int(input("Enter Student ID to update: "))
        new_name = input("Enter new name: ")
        new_age = input("Enter new age: ")
        new_course = input("Enter new course: ")

        cursor.execute("""
        UPDATE students
        SET name=?, age=?, course=?
        WHERE id=?
        """, (new_name, new_age, new_course, student_id))

        conn.commit()

        if cursor.rowcount == 0:
            print("❌ Student ID not found.")
        else:
            print("✅ Student updated successfully!")

    except

