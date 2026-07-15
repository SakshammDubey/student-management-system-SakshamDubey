# import student.py as student


# print("Menu")
# print("==============================")
# print(" Student Management System")
# print("==============================")

# choice= int(input("Enter your choice: "))
# if choice == 1:
#     pass
# elif choice == 2:
#     pass
# elif choice == 3:
#     pass
# elif choice == 4:
#     pass
# elif choice == 5:
#     pass
# elif choice == 6:
#     pass
# elif choice == 7:
#     pass
# else:
#     print("Please! enter a valid choice")


from student import Manage_Student
manager = Manage_Student()
def main():
    while True:
        print("Menu")
        print("==============================")
        print(" Student Management System")
        print("==============================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Delete Student")
        print("6. Show Topper")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == '1':
            try:
                roll_no = int(input("Roll Number: "))
                name = input("Name: ")
                marks = int(input("Marks (0-100): "))
                if 0 <= marks <= 100:
                    if manager.add_student(roll_no, name, marks):
                        print("Student Added Successfully")
                    else:
                        print("Error: Roll Number already exists.")
                else:
                    print("Invalid Marks!")
            except ValueError:
                print("Invalid input!")

        elif choice == '2':
            if not manager.students:
                print("No Student found.")
            else:
                for student in manager.students:
                    student.display_students()

        elif choice == '3':
            roll_no = int(input("Enter Roll Number: "))
            student = manager.search_student(roll_no)
            if student:
                student.display_students()
            else:
                print("Student Not Found")

        elif choice == '4':
            roll_no = int(input("Enter Roll Number: "))
            marks = int(input("Enter new marks: "))
            if manager.update_marks(roll_no, marks):
                print("Marks Updated Successfully")
            else:
                print("Student Not Found or Invalid Marks")

        elif choice == '5':
            roll_no = int(input("Enter Roll Number to delete: "))
            if manager.delete_student(roll_no):
                print("Student Deleted Successfully")
            else:
                print("Student Not Found")

        elif choice == '6':
            if not manager.students:
                print("No records to evaluate.")
            else:
                topper = manager.display_topper(None)  # Argument not needed
                print("\nTopper Student")
                topper.display_students()

        elif choice == '7':
            print("Exited")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
