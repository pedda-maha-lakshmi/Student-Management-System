
students = []

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = input("Enter student age: ")

        student = {
            "name": name,
            "age": age
        }

        students.append(student)
        print("Student added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No students found!")
        else:
            for student in students:
                print("Name:", student["name"])
                print("Age:", student["age"])

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
