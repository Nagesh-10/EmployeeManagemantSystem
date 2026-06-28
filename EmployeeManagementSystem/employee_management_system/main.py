"""
main.py
-------
Command-line interface for the Employee Management System.
Run this file to launch the interactive menu.

    python main.py
"""

from employee_manager import EmployeeManager, ValidationError


def print_employee(emp: dict):
    print("-" * 50)
    print(f"ID         : {emp['emp_id']}")
    print(f"Name       : {emp['name']}")
    print(f"Age        : {emp['age']}")
    print(f"Department : {emp['department']}")
    print(f"Salary     : {emp['salary']}")
    print(f"Email      : {emp['email']}")
    print("-" * 50)


def prompt(label):
    return input(f"{label}: ").strip()


def add_employee_flow(manager: EmployeeManager):
    print("\n--- Add New Employee ---")
    try:
        name = prompt("Name")
        age = prompt("Age")
        department = prompt("Department")
        salary = prompt("Salary")
        email = prompt("Email")

        emp_id = manager.add_employee(name, age, department, salary, email)
        print(f"\n✔ Employee added successfully with ID {emp_id}.")
    except ValidationError as ve:
        print(f"\n✘ Invalid input: {ve}")
    except RuntimeError as re_:
        print(f"\n✘ {re_}")


def view_all_flow(manager: EmployeeManager):
    print("\n--- All Employees ---")
    try:
        employees = manager.get_all_employees()
        if not employees:
            print("No employees found.")
        for emp in employees:
            print_employee(emp)
    except RuntimeError as re_:
        print(f"\n✘ {re_}")


def search_employee_flow(manager: EmployeeManager):
    print("\n--- Search Employee ---")
    try:
        term = prompt("Enter ID, name, or email to search")
        results = manager.search_employee(term)
        if not results:
            print("No matching employees found.")
        for emp in results:
            print_employee(emp)
    except ValidationError as ve:
        print(f"\n✘ Invalid input: {ve}")
    except RuntimeError as re_:
        print(f"\n✘ {re_}")


def update_employee_flow(manager: EmployeeManager):
    print("\n--- Update Employee ---")
    try:
        emp_id = prompt("Enter Employee ID to update")
        existing = manager.get_employee_by_id(emp_id)
        if not existing:
            print(f"No employee found with ID {emp_id}.")
            return

        print("Leave a field blank to keep its current value.")
        print_employee(existing)

        fields = {}
        name = prompt(f"New Name [{existing['name']}]")
        if name:
            fields["name"] = name
        age = prompt(f"New Age [{existing['age']}]")
        if age:
            fields["age"] = age
        department = prompt(f"New Department [{existing['department']}]")
        if department:
            fields["department"] = department
        salary = prompt(f"New Salary [{existing['salary']}]")
        if salary:
            fields["salary"] = salary
        email = prompt(f"New Email [{existing['email']}]")
        if email:
            fields["email"] = email

        if not fields:
            print("\nNo changes entered. Update cancelled.")
            return

        manager.update_employee(emp_id, **fields)
        print(f"\n✔ Employee {emp_id} updated successfully.")
    except ValidationError as ve:
        print(f"\n✘ Invalid input: {ve}")
    except RuntimeError as re_:
        print(f"\n✘ {re_}")


def delete_employee_flow(manager: EmployeeManager):
    print("\n--- Delete Employee ---")
    try:
        emp_id = prompt("Enter Employee ID to delete")
        confirm = prompt(f"Are you sure you want to delete employee {emp_id}? (y/n)")
        if confirm.lower() != "y":
            print("Delete cancelled.")
            return
        manager.delete_employee(emp_id)
        print(f"\n✔ Employee {emp_id} deleted successfully.")
    except ValidationError as ve:
        print(f"\n✘ Invalid input: {ve}")
    except RuntimeError as re_:
        print(f"\n✘ {re_}")


def main():
    manager = EmployeeManager()

    menu = """
========================================
   EMPLOYEE MANAGEMENT SYSTEM
========================================
1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Exit
========================================
"""

    while True:
        print(menu)
        choice = prompt("Enter your choice (1-6)")

        if choice == "1":
            add_employee_flow(manager)
        elif choice == "2":
            view_all_flow(manager)
        elif choice == "3":
            search_employee_flow(manager)
        elif choice == "4":
            update_employee_flow(manager)
        elif choice == "5":
            delete_employee_flow(manager)
        elif choice == "6":
            print("\nExiting Employee Management System. Goodbye!")
            break
        else:
            print("\n✘ Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Exiting.")
    except Exception as e:
        # Catch-all so the program never crashes with a raw traceback
        print(f"\n✘ An unexpected error occurred: {e}")
