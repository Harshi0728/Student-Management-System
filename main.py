import json
students = []

def menu():
    print("\n========== Student Management System ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Grade")
    print("7. Save Data")
    print("8. Exit")


def add_student():
    id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    marks = float(input("Enter Marks: "))

    student = {
        "id": id,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }

    students.append(student)

    print("\n✅ Student added successfully!")

def view_students():
    if len(students) == 0:
        print("\nNo students found!")

    else:
        print("\n========== Student Records ==========")

        for student in students:
            print("----------------------------")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("Marks:", student["marks"])
def search_student():
    search_name = input("\nEnter student name to search: ")

    found = False

    for student in students:
        if student["name"].lower() == search_name.lower():
            print("\nStudent Found!")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("Marks:", student["marks"])

            found = True
            break

    if not found:
        print("\nStudent not found!")
def update_student():
    student_id = input("\nEnter Student ID to update: ")

    found = False

    for student in students:
        if student["id"] == student_id:

            student["name"] = input("Enter New Name: ")
            student["age"] = input("Enter New Age: ")
            student["course"] = input("Enter New Course: ")
            student["marks"] = float(input("Enter New Marks: "))

            print("\n✅ Student Updated Successfully!")

            found = True
            break

    if not found:
        print("\nStudent not found!")
def delete_student():
    student_id = input("\nEnter Student ID to delete: ")

    found = False

    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            print("\n✅ Student Deleted Successfully!")

            found = True
            break

    if not found:
        print("\nStudent not found!")
def calculate_grade():
    student_id = input("\nEnter Student ID: ")

    found = False

    for student in students:
        if student["id"] == student_id:

            marks = student["marks"]

            if marks >= 90:
                grade = "A"

            elif marks >= 80:
                grade = "B"

            elif marks >= 70:
                grade = "C"

            elif marks >= 60:
                grade = "D"

            else:
                grade = "F"

            print("\nStudent Name:", student["name"])
            print("Marks:", marks)
            print("Grade:", grade)

            found = True
            break

    if not found:
        print("Student not found!")
def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

    print("\n✅ Data Saved Successfully!")

def load_data():
    try:
        with open("students.json", "r") as file:
            students.extend(json.load(file))

        print("Data loaded successfully!")

    except FileNotFoundError:
        print("No previous data found. Starting with an empty list.")
load_data()

while True:
    menu()

    choice = input("\nEnter your choice: ")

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
     calculate_grade()

    elif choice == "7":
     save_data() 
 
    elif choice == "8":
     print("Thank you for using Student Management System!")
     break

else:
     print("Feature coming soon...")
