# Employee Management System (Python + MySQL)

A command-line CRUD application for managing employee records, built with
Python and MySQL.

## Features
- Add new employees
- View all employees
- Search employees by ID, name, or email
- Update employee details
- Delete employees
- Input validation (name format, age range, salary, email format)
- Exception handling for database and validation errors

## Project Structure
```
employee_management_system/
├── schema.sql            # MySQL database & table creation script
├── db_connection.py      # MySQL connection handler
├── employee_manager.py   # CRUD logic + validation
├── main.py                # CLI menu (entry point)
└── requirements.txt       # Python dependencies
```

## Setup

### 1. Install MySQL
Make sure MySQL Server is installed and running on your machine.

### 2. Create the database
Run the schema script in MySQL (e.g. via MySQL Workbench, `mysql` CLI, or phpMyAdmin):
```bash
mysql -u root -p < schema.sql
```
This creates the `employee_db` database and `employees` table.

### 3. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure your database credentials
Open `db_connection.py` and update the `DB_CONFIG` dictionary with your
MySQL username, password, and host:
```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "employee_db"
}
```

### 5. Run the application
```bash
python main.py
```

## Sample Menu
```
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
```

## Validation Rules
| Field      | Rule                                      |
|------------|--------------------------------------------|
| Name       | Letters and spaces only, not empty          |
| Age        | Whole number between 18 and 65              |
| Department | Not empty                                   |
| Salary     | Positive number                             |
| Email      | Must match a valid email format, must be unique |

## Notes
- Database connections are opened and closed per operation to keep things
  simple and avoid stale/timed-out connections.
- All database errors and validation errors are caught and shown as
  friendly messages instead of raw tracebacks.
- You can extend this project by adding features like department-wise
  reports, salary statistics, or a GUI (Tkinter) / web frontend (Flask).
