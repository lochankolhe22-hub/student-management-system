import mysql.connector

# ---------- CONNECT DATABASE ----------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Lochan@123",   # change this
    database="student_db"
)

cursor = conn.cursor()

# ---------- ADD STUDENT ----------
def add_student():
    name = input("Enter name: ")
    roll_no = input("Enter roll no: ")
    marks = int(input("Enter marks: "))

    query = "INSERT INTO students (name, roll_no, marks) VALUES (%s, %s, %s)"
    values = (name, roll_no, marks)

    cursor.execute(query, values)
    conn.commit()

    print("Student added successfully!")

# ---------- VIEW STUDENTS ----------
def view_students():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    print("\n--- STUDENT RECORDS ---")
    for row in records:
        print(row)

# ---------- UPDATE STUDENT ----------
def update_student():
    roll_no = input("Enter roll no to update marks: ")
    new_marks = int(input("Enter new marks: "))

    query = "UPDATE students SET marks=%s WHERE roll_no=%s"
    values = (new_marks, roll_no)

    cursor.execute(query, values)
    conn.commit()

    print("Student updated successfully!")

# ---------- DELETE STUDENT ----------
def delete_student():
    roll_no = input("Enter roll no to delete: ")

    query = "DELETE FROM students WHERE roll_no=%s"
    values = (roll_no,)

    cursor.execute(query, values)
    conn.commit()

    print("Student deleted successfully!")

# ---------- MENU ----------
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")