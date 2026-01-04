# Student Management System

students = {}

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))
    students[roll] = {"name": name, "marks": marks}
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No students found.\n")
        return
    print("\n--- Student List ---")
    for roll, details in students.items():
        print(f"Roll: {roll}, Name: {details['name']}, Marks: {details['marks']}")
    print()

def search_student():
    roll = input("Enter Roll Number to search: ")
    if roll in students:
        s = students[roll]
        print(f"Found → Name: {s['name']}, Marks: {s['marks']}\n")
    else:
        print("Student not found.\n")

def update_marks():
    roll = input("Enter Roll Number to update marks: ")
    if roll in students:
        new_marks = float(input("Enter new marks: "))
        students[roll]["marks"] = new_marks
        print("Marks updated successfully!\n")
    else:
        print("Student not found.\n")

def delete_student():
    roll = input("Enter Roll Number to delete: ")
    if roll in students:
        del students[roll]
        print("Student deleted successfully!\n")
    else:
        print("Student not found.\n")

def menu():
    while True:
        print("====== Student Management System ======")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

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
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

# Run the program
menu()
