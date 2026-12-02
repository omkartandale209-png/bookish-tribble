
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)


class StudentMgmtSystem:
    def __init__(self):
        self.students_list = []

    # Insert Student
    def insert_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.students_list.append(student)
        print("Student inserted successfully!")

    # Display Students
    def display_student(self):
        if len(self.students_list) == 0:
            print("No students found!")
        else:
            for student in self.students_list:
                student.display()
                print("----------------")

    # Delete Student
    def delete_student(self, roll_no):
        for student in self.students_list:
            if student.roll_no == roll_no:
                self.students_list.remove(student)
                print("Student deleted successfully!")
                return

        print("Student not found!")


def main():
    system = StudentMgmtSystem()

    while True:
        print("\n===== Student Management System =====")
        print("1. Insert Student")
        print("2. Display Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter Name: ")
            roll_no = int(input("Enter Roll No: "))
            marks = int(input("Enter Marks: "))

            system.insert_student(name, roll_no, marks)

        elif choice == 2:
            system.display_student()

        elif choice == 3:
            roll_no = int(input("Enter Roll No to delete: "))
            system.delete_student(roll_no)

        elif choice == 4:
            print("Thank you! Exiting...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
