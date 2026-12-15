
import sqlite3
import re
from datetime import datetime
from database import connect_db


# Function to get valid employee name
def get_valid_name():
    while True:
        name = input("Enter employee name: ").strip()

        if name and name.replace(" ", "").isalpha():
            return name
        else:
            print("Please enter a valid name using letters only.")


# Function to get valid age
def get_valid_age():
    while True:
        try:
            age = int(input("Enter age: "))

            if 1 <= age <= 120:
                return age
            else:
                print("Age must be between 1 and 120.")

        except ValueError:
            print("Please enter age as a number.")


# Function to get valid email
def get_valid_email():
    pattern = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'

    while True:
        email = input("Enter email: ").strip()

        if re.match(pattern, email):
            return email
        else:
            print("Invalid email format. Please try again.")


# Function to get valid phone number
def get_valid_phone():
    while True:
        phone = input("Enter phone number: ").strip()

        if phone.isdigit() and len(phone) == 10:
            return phone
        else:
            print("Please enter a valid 10-digit phone number.")


# Function to get valid salary
def get_valid_salary():
    while True:
        try:
            salary = float(input("Enter salary: "))

            if salary >= 0:
                return salary
            else:
                print("Salary cannot be negative.")

        except ValueError:
            print("Please enter a valid salary.")


# Function to get valid joining date
def get_valid_joining_date():
    while True:
        joining_date = input(
            "Enter joining date (YYYY-MM-DD): "
        ).strip()

        try:
            datetime.strptime(joining_date, "%Y-%m-%d")
            return joining_date

        except ValueError:
            print("Invalid date. Use YYYY-MM-DD format.")


# Function to add employee
def add_employee():

    print("\n===== ADD EMPLOYEE =====")

    name = get_valid_name()
    age = get_valid_age()

    gender = input("Enter gender: ").strip()
    while not gender:
        print("Gender cannot be empty.")
        gender = input("Enter gender: ").strip()

    email = get_valid_email()
    phone = get_valid_phone()

    department = input("Enter department: ").strip()
    while not department:
        print("Department cannot be empty.")
        department = input("Enter department: ").strip()

    designation = input("Enter designation: ").strip()
    while not designation:
        print("Designation cannot be empty.")
        designation = input("Enter designation: ").strip()

    salary = get_valid_salary()
    joining_date = get_valid_joining_date()

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO employees
            (name, age, gender, email, phone, department,
             designation, salary, joining_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            name,
            age,
            gender,
            email,
            phone,
            department,
            designation,
            salary,
            joining_date
        ))

        conn.commit()

        employee_id = cursor.lastrowid

        print("\nEmployee added successfully!")
        print("Employee ID:", employee_id)

    except sqlite3.IntegrityError:
        print("\nError: This email address already exists.")

    except sqlite3.Error as error:
        print("\nDatabase error:", error)

    finally:
        conn.close()


# Function to view all employees
def view_employees():

    print("\n========== EMPLOYEE RECORDS ==========")

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT * FROM employees")

        employees = cursor.fetchall()

        if not employees:
            print("\nNo employee records found.")
            return

        for employee in employees:

            print("\n----------------------------------------")
            print("Employee ID:", employee[0])
            print("Name:", employee[1])
            print("Age:", employee[2])
            print("Gender:", employee[3])
            print("Email:", employee[4])
            print("Phone:", employee[5])
            print("Department:", employee[6])
            print("Designation:", employee[7])
            print("Salary:", employee[8])
            print("Joining Date:", employee[9])

        print("\n----------------------------------------")

    except sqlite3.Error as error:
        print("Database error:", error)

    finally:
        conn.close()

