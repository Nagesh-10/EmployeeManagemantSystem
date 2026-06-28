"""
employee_manager.py
--------------------
Core business logic for the Employee Management System.
Implements Create, Read, Update, Delete (CRUD) operations against
the `employees` table in MySQL, with input validation and exception
handling at every step.
"""

import re
from mysql.connector import Error
from db_connection import get_connection


class ValidationError(Exception):
    """Raised when user-supplied data fails a validation rule."""
    pass


class EmployeeManager:
    """Encapsulates all database operations for employee records."""

    # ---------------------------------------------------------------
    # Validation helpers
    # ---------------------------------------------------------------
    @staticmethod
    def validate_name(name: str) -> str:
        name = name.strip()
        if not name:
            raise ValidationError("Name cannot be empty.")
        if not re.match(r"^[A-Za-z ]+$", name):
            raise ValidationError("Name must contain only letters and spaces.")
        return name

    @staticmethod
    def validate_age(age) -> int:
        try:
            age = int(age)
        except (ValueError, TypeError):
            raise ValidationError("Age must be a whole number.")
        if not (18 <= age <= 65):
            raise ValidationError("Age must be between 18 and 65.")
        return age

    @staticmethod
    def validate_department(department: str) -> str:
        department = department.strip()
        if not department:
            raise ValidationError("Department cannot be empty.")
        return department

    @staticmethod
    def validate_salary(salary) -> float:
        try:
            salary = float(salary)
        except (ValueError, TypeError):
            raise ValidationError("Salary must be a number.")
        if salary <= 0:
            raise ValidationError("Salary must be greater than 0.")
        return salary

    @staticmethod
    def validate_email(email: str) -> str:
        email = email.strip()
        pattern = r"^[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}$"
        if not re.match(pattern, email):
            raise ValidationError("Email format is invalid.")
        return email

    def validate_employee_data(self, name, age, department, salary, email):
        """Runs all field validators and returns the cleaned values."""
        return (
            self.validate_name(name),
            self.validate_age(age),
            self.validate_department(department),
            self.validate_salary(salary),
            self.validate_email(email),
        )

    # ---------------------------------------------------------------
    # CREATE
    # ---------------------------------------------------------------
    def add_employee(self, name, age, department, salary, email):
        """Inserts a new employee record after validating the input."""
        name, age, department, salary, email = self.validate_employee_data(
            name, age, department, salary, email
        )

        query = """
            INSERT INTO employees (name, age, department, salary, email)
            VALUES (%s, %s, %s, %s, %s)
        """
        connection = None
        try:
            connection = get_connection()
            cursor = connection.cursor()
            cursor.execute(query, (name, age, department, salary, email))
            connection.commit()
            return cursor.lastrowid
        except Error as e:
            if connection:
                connection.rollback()
            if "Duplicate entry" in str(e):
                raise ValidationError(f"An employee with email '{email}' already exists.")
            raise RuntimeError(f"Database error while adding employee: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    # ---------------------------------------------------------------
    # READ
    # ---------------------------------------------------------------
    def get_all_employees(self):
        """Returns a list of all employee records."""
        connection = None
        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM employees ORDER BY emp_id")
            return cursor.fetchall()
        except Error as e:
            raise RuntimeError(f"Database error while fetching employees: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    def search_employee(self, search_term):
        """
        Searches employees by ID, name (partial match), or email.
        Accepts a string; if it's numeric, also matches against emp_id.
        """
        if not str(search_term).strip():
            raise ValidationError("Search term cannot be empty.")

        connection = None
        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)

            if str(search_term).isdigit():
                query = """
                    SELECT * FROM employees
                    WHERE emp_id = %s OR name LIKE %s OR email LIKE %s
                """
                params = (int(search_term), f"%{search_term}%", f"%{search_term}%")
            else:
                query = """
                    SELECT * FROM employees
                    WHERE name LIKE %s OR email LIKE %s
                """
                params = (f"%{search_term}%", f"%{search_term}%")

            cursor.execute(query, params)
            return cursor.fetchall()
        except Error as e:
            raise RuntimeError(f"Database error while searching employees: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    def get_employee_by_id(self, emp_id):
        """Fetches a single employee by primary key. Returns None if not found."""
        try:
            emp_id = int(emp_id)
        except (ValueError, TypeError):
            raise ValidationError("Employee ID must be a number.")

        connection = None
        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM employees WHERE emp_id = %s", (emp_id,))
            return cursor.fetchone()
        except Error as e:
            raise RuntimeError(f"Database error while fetching employee: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    # ---------------------------------------------------------------
    # UPDATE
    # ---------------------------------------------------------------
    def update_employee(self, emp_id, **fields):
        """
        Updates one or more fields for an employee.
        Example: update_employee(3, salary=55000, department="HR")
        Only validated, non-empty fields are applied.
        """
        try:
            emp_id = int(emp_id)
        except (ValueError, TypeError):
            raise ValidationError("Employee ID must be a number.")

        if not fields:
            raise ValidationError("No fields provided to update.")

        validators = {
            "name": self.validate_name,
            "age": self.validate_age,
            "department": self.validate_department,
            "salary": self.validate_salary,
            "email": self.validate_email,
        }

        set_clauses = []
        values = []
        for field, value in fields.items():
            if field not in validators:
                raise ValidationError(f"'{field}' is not a valid employee field.")
            clean_value = validators[field](value)
            set_clauses.append(f"{field} = %s")
            values.append(clean_value)

        values.append(emp_id)
        query = f"UPDATE employees SET {', '.join(set_clauses)} WHERE emp_id = %s"

        connection = None
        try:
            connection = get_connection()
            cursor = connection.cursor()
            cursor.execute(query, tuple(values))
            connection.commit()
            if cursor.rowcount == 0:
                raise ValidationError(f"No employee found with ID {emp_id}.")
            return cursor.rowcount
        except Error as e:
            if connection:
                connection.rollback()
            if "Duplicate entry" in str(e):
                raise ValidationError("Another employee already uses that email.")
            raise RuntimeError(f"Database error while updating employee: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()

    # ---------------------------------------------------------------
    # DELETE
    # ---------------------------------------------------------------
    def delete_employee(self, emp_id):
        """Deletes an employee record by ID."""
        try:
            emp_id = int(emp_id)
        except (ValueError, TypeError):
            raise ValidationError("Employee ID must be a number.")

        connection = None
        try:
            connection = get_connection()
            cursor = connection.cursor()
            cursor.execute("DELETE FROM employees WHERE emp_id = %s", (emp_id,))
            connection.commit()
            if cursor.rowcount == 0:
                raise ValidationError(f"No employee found with ID {emp_id}.")
            return cursor.rowcount
        except Error as e:
            if connection:
                connection.rollback()
            raise RuntimeError(f"Database error while deleting employee: {e}")
        finally:
            if connection and connection.is_connected():
                cursor.close()
                connection.close()
