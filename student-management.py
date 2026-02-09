students = []

def add_student():
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students.append({"name": name, "marks": marks})
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students found")
    for s in students:
        print("Name:", s["name"], "| Marks:", s["marks"])

def search_student():
    name = input("Enter name to search: ")
    for s in students:
        if s["name"] == name:
            print("Found:", s)
            return
    print("Student not found")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        break
    else:
        print("Invalid choice")
