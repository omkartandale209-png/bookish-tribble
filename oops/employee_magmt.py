
class Employee:
    def __init__(self, name, emp_id, salary, department):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
        self.department = department

    def display(self):
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)
        print("Department:", self.department)


class EmployeeMgmtSystem:
    def __init__(self):
        self.employee_list = []

    # Insert Employee
    def insert_employee(self, name, emp_id, salary, department):
        employee = Employee(name, emp_id, salary, department)
        self.employee_list.append(employee)
        print("Employee inserted successfully!")

    # Display Employees
    def display_employee(self):
        if len(self.employee_list) == 0:
            print("No employees found!")
        else:
            for employee in self.employee_list:
                employee.display()
                print("----------------")

    # Delete Employee
    def delete_employee(self, emp_id):
        for employee in self.employee_list:
            if employee.emp_id == emp_id:
                self.employee_list.remove(employee)
                print("Employee deleted successfully!")
                return

        print("Employee not found!")


def main():
    system = EmployeeMgmtSystem()

    while True:
        print("\n Employee Management System")
        print("1. Insert Employee")
        print("2. Display Employees")
        print("3. Delete Employee")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter Employee Name: ")
            emp_id = int(input("Enter Employee ID: "))
            salary = float(input("Enter Salary: "))
            department = input("Enter Department: ")

            system.insert_employee(name, emp_id, salary, department)

        elif choice == 2:
            system.display_employee()

        elif choice == 3:
            emp_id = int(input("Enter Employee ID to delete: "))
            system.delete_employee(emp_id)

        elif choice == 4:
            print("Thank you! Exiting...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
