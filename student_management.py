students = {}

def add_student():
    roll_no = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    course = input("Enter Course: ")

    if roll_no in students:
        print("Student already exists!")
    else:
        students[roll_no] = {
            "name": name,
            "course": course
        }
        print("Student added successfully!")

def view_students():
    if not students:
        print("No students found.")
    else:
        print("\nStudent Records:")
        for roll, details in students.items():
            print(f"Roll No: {roll}, Name: {details['name']}, Course: {details['course']}")

def update_student():
    roll_no = input("Enter Roll Number to Update: ")
    if roll_no in students:
        name = input("Enter New Name: ")
        course = input("Enter New Course: ")
        students[roll_no]["name"] = name
        students[roll_no]["course"] = course
        print("Student updated successfully!")
    else:
        print("Student not found!")

def delete_student():
    roll_no = input("Enter Roll Number to Delete: ")
    if roll_no in students:
        del students[roll_no]
        print("Student deleted successfully!")
    else:
        print("Student not found!")

def menu():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.")

menu()
