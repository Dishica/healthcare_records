import json
import os

FILE_NAME = "students.json"

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def add_student(data):
    student_id = input("Enter Student ID: ")
    if student_id in data:
        print("Student ID already exists.\n")
        return
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    data[student_id] = {"Name": name, "Age": age, "Course": course}
    save_data(data)
    print("Student added successfully.\n")

def view_all_students(data):
    if not data:
        print("No student records found.\n")
    else:
        for sid, info in data.items():
            print(f"ID: {sid}, Name: {info['Name']}, Age: {info['Age']}, Course: {info['Course']}")
        print()

def search_student(data):
    student_id = input("Enter Student ID to search: ")
    if student_id in data:
        info = data[student_id]
        print(f"ID: {student_id}, Name: {info['Name']}, Age: {info['Age']}, Course: {info['Course']}\n")
    else:
        print("Student not found.\n")

def update_student(data):
    student_id = input("Enter Student ID to update: ")
    if student_id in data:
        name = input("Enter new Name: ")
        age = input("Enter new Age: ")
        course = input("Enter new Course: ")
        data[student_id] = {"Name": name, "Age": age, "Course": course}
        save_data(data)
        print("Student record updated.\n")
    else:
        print("Student not found.\n")

def delete_student(data):
    student_id = input("Enter Student ID to delete: ")
    if student_id in data:
        del data[student_id]
        save_data(data)
        print("Student record deleted.\n")
    else:
        print("Student not found.\n")

def main():
    data = load_data()
    while True:
        print("Student Management Record System")
        print("1. Add Student Record")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student Record")
        print("5. Delete Student Record")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            add_student(data)
        elif choice == '2':
            view_all_students(data)
        elif choice == '3':
            search_student(data)
        elif choice == '4':
            update_student(data)
        elif choice == '5':
            delete_student(data)
        elif choice == '6':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.\n")

main()