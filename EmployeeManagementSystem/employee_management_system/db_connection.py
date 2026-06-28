"""
db_connection.py
----------------
Handles the MySQL database connection for the Employee Management System.
Keeping the connection logic in its own module makes it easy to change
credentials or swap databases without touching the business logic.
"""

import mysql.connector
from mysql.connector import Error

# ---------------------------------------------------------------------------
# Update these values to match your local MySQL setup.
# ---------------------------------------------------------------------------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",   # <-- change this
    "database": "employee_db"
}


def get_connection():
    """
    Creates and returns a new MySQL connection using DB_CONFIG.
    Raises a clear, friendly error if the connection fails so the
    calling code can handle it gracefully instead of crashing.
    """
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            return connection
    except Error as e:
        raise ConnectionError(f"Could not connect to MySQL database: {e}")
