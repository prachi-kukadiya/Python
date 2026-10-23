# print("Welcome to student management system ")

students = [
    {"id": 1, "name": "Alice", "marks": 85},
    {"id": 2, "name": "Bob", "marks": 78},
    {"id": 3, "name": "Charlie", "marks": 92},
    {"id": 4, "name": "Michael", "marks": 80}
]
print("\n----- STUDENT MANAGEMENT SYSTEM -----")
print("1. Add a new student")
print("2. Display all students' name and marks")
print("3. Remove a student")
print("4. Update student marks")
print("5. Search student by ID")
print("6. Sort students by marks")
print("7. Display students scoring more than 80")
print("8. End programme")

choice = int(input("Enter your choice from the above options : "))


if choice == 1:
    student_id= int(input("Enter student ID :"))
    name = input("Enter student name : ")
    marks = int(input("Enter student marks : "))
    
    new_student = {
        "id":student_id,
        "name":name,
        "marks":marks
    }


    students.append(new_student)
    print("Student added successfully!")
    print(students)


elif choice == 2:
    for student in students:
        print("Name :",student["name"])
        print("Marks :",student["marks"])


elif choice == 3:
    student_id= int(input("Enter student ID to remove :"))
    found=False

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            found = True
            print("Student removed successfully!")
            break

    if found==False:
        print("Student not found!")

    print("Updated list :",students)


elif choice == 4:
    student_id = int(input("Enter student ID: "))
    found = False

    for student in students:
        if student["id"]==student_id:
            student["marks"]==int(input("Enter new marks :"))
            found = True
            print("Marks updated successfully!")
            break

    if found == False:
        print("Student not found!")
    
    print("Updated list :", students)


elif choice == 5:
    student_id = int(input("Enter student ID to search: "))
    found = False

    for student in students:
        if student["id"] == student_id:
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            found = True
            break

    if found == False:
        print("Student not found!")

elif choice == 6:
    students.sort(key=lambda student: student["marks"], reverse = True)

    print("Students sorted by marks :")
    for student in students:
        print(student)
    

elif choice == 7:
    print("Students scoring more than 80 marks:")
    found = False

    for student in students :
        if student ["marks"]>80:
            print(student)
            found= True

    if found == False:
        print("No students scored more than 80 marks.")

elif choice == 8:
     print("Thank you for using the program!")

else:
    print("Invalid choice! Please enter a number from 1 to 8.")