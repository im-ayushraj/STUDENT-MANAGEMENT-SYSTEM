

#initialising dictionary
student_grades ={ }


#Add new student

def add_student(name,grade):
    student_grades[name] = grade
    #[sagar] = 100

    print(f"Added {name} with a {grade}")

#update a student

def update_student(name,grade):
    if name in student_grades:
        student_grades[name] = grade
        print(f"Updated {name}'s grade to {grade}")
    else:
        print(f"Student {name} not found.")


def delete_student(name):
    if name in student_grades:
        del student_grades[name]
        print(f"Deleted {name} from records.")
    else:
        print(f"Student {name} not found.")

def view_students():
    if student_grades:
        print("Student Grades:")
        for name, grade in student_grades.items():
            print(f"{name}: {grade}")
    else:
        print("No students found.")


def main():
    print("Welcome to the Student Grade Management System")
    print("1. Add Student")
    print("2. Update Student")
    print("3. Delete Student")
    print("4. View Students")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")
    if choice == '1':
        name = input("Enter student name: ")
        grade = input("Enter student grade: ")
        add_student(name, grade)
    elif choice == '2':
        name = input("Enter student name to update: ")
        grade = input("Enter new grade: ")
        update_student(name, grade)
    elif choice == '3':
        name = input("Enter student name to delete: ")
        delete_student(name)
    elif choice == '4':
        view_students()
    elif choice == '5':
        print("Exiting the program.")
        return
    else:
        print("Invalid choice. Please try again.")

if __name__ == "__main__":
    while True:
        main()





