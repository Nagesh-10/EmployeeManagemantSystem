-- Employee Management System - Database Schema
-- Run this once in MySQL before using the application.

CREATE DATABASE IF NOT EXISTS employee_db;
USE employee_db;

CREATE TABLE IF NOT EXISTS employees (
    emp_id      INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    age         INT NOT NULL,
    department  VARCHAR(100) NOT NULL,
    salary      DECIMAL(10, 2) NOT NULL,
    email       VARCHAR(150) UNIQUE NOT NULL,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Optional: sample data for testing
-- INSERT INTO employees (name, age, department, salary, email)
-- VALUES ('Ravi Kumar', 28, 'IT', 45000.00, 'ravi.kumar@example.com');
