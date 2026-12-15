# Employee Management System

## 1. Project Overview

The Employee Management System is a command-line application developed using Python and SQLite. It is designed to manage employee information efficiently through a menu-driven interface.

The application allows users to add, view, search, update, and delete employee records. It also provides department-based employee searching, input validation, and exception handling.

The project demonstrates how Python can interact with an SQLite database to perform CRUD (Create, Read, Update, Delete) operations.

## 2. Project Objectives

- Develop an employee record management application using Python.
- Understand database connectivity using SQLite.
- Perform CRUD operations using SQL queries.
- Implement input validation.
- Handle application and database errors.
- Prevent duplicate employee email addresses.
- Learn Python project organization.
- Practice software testing.
- Use Git and GitHub for version control.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| SQLite | Database management |
| SQL | Database operations |
| Regular Expressions | Email validation |
| VS Code | Code editor |
| Git | Version control |
| GitHub | Source code hosting |
| unittest | Automated testing |

## 4. Project Features

### 1. Add Employee
- Accepts employee details.
- Generates a unique employee ID automatically.
- Saves employee information in the database.
- Prevents duplicate email addresses.

### 2. View All Employees
- Displays all employee records.
- Shows employee ID, name, age, gender, email, phone, department, designation, salary, and joining date.
- Displays a message if no records are available.

### 3. Search Employee by ID
- Searches for an employee using their unique ID.
- Displays complete employee information.
- Displays an appropriate message if the employee does not exist.

### 4. Update Employee
- Allows modification of existing employee information.
- Checks whether the employee ID exists.
- Updates employee details in the database.
- Handles duplicate email addresses.

### 5. Delete Employee
- Deletes an employee using their employee ID.
- Checks whether the employee exists.
- Asks for confirmation before deletion.

### 6. Search by Department
- Searches employees using department names.
- Displays all matching employee records.
- Supports case-insensitive department searching.

### 7. Input Validation
- Validates employee names.
- Checks age between 1 and 120.
- Validates email format.
- Checks for a 10-digit phone number.
- Prevents negative salary values.
- Validates joining dates.

### 8. Exception Handling
- Handles invalid numerical input.
- Handles duplicate email errors.
- Handles database-related exceptions.
- Displays meaningful error messages.

## 5. Employee Database Design

The application uses SQLite as its database.

**Database name:** `employees.db`

**Table name:** `employees`

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key, auto-increment |
| name | TEXT | Employee name |
| age | INTEGER | Employee age |
| gender | TEXT | Employee gender |
| email | TEXT | Unique email address |
| phone | TEXT | Contact number |
| department | TEXT | Department name |
| designation | TEXT | Job designation |
| salary | REAL | Employee salary |
| joining_date | TEXT | Employee joining date |

### Database Constraints

- Employee ID is the primary key.
- Employee ID is generated automatically.
- Email addresses must be unique.
- Required fields cannot be empty.
- Age must be between 1 and 120.
- Salary cannot be negative.

## 6. Project Folder Structure

```text
Employee-Management-System/
│
├── database/
│   └── employees.db
│
├── tests/
│   ├── test_employee.py
│   └── test_report.md
│
├── database.py
├── employee.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── venv/
```

### File Descriptions

**database.py**
- Establishes the SQLite database connection.
- Creates the database directory.
- Creates the employees table.

**employee.py**
- Contains employee-related functions.
- Implements add, view, search, update, and delete operations.
- Contains validation and exception handling.

**main.py**
- Contains the main application menu.
- Connects all employee operations.
- Handles user menu selections.

**tests/test_employee.py**
- Contains automated test cases using Python unittest.

**tests/test_report.md**
- Documents manual testing scenarios and their results.

**requirements.txt**
- Documents the project's dependencies.

**README.md**
- Provides project documentation and execution instructions.

**.gitignore**
- Prevents unnecessary files, virtual environments, and local databases from being uploaded to GitHub.

## 7. Step-by-Step Project Development

### Step 1: Project Setup

1. Created a project folder named Employee-Management-System.
2. Opened the project in Visual Studio Code.
3. Created a Python virtual environment.
4. Activated the virtual environment.
5. Created the required Python files and folders.
6. Created a `.gitignore` file.
7. Initialized Git and connected the local project to GitHub.

Virtual environment creation:

```bash
python -m venv venv
```

Activation on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 2: Database Creation

1. Created `database.py`.
2. Imported the SQLite3 module.
3. Created a database connection function.
4. Defined the database file path.
5. Created the employees table using SQL.
6. Added database constraints.
7. Used commit and close operations.

### Step 3: Add Employee Functionality

1. Created the `add_employee()` function.
2. Accepted employee details from the user.
3. Validated employee information.
4. Connected to the SQLite database.
5. Inserted employee records using SQL INSERT.
6. Prevented duplicate email addresses.
7. Displayed the generated employee ID.

### Step 4: View All Employees

1. Created the `view_employees()` function.
2. Retrieved records using SQL SELECT.
3. Used `fetchall()` to retrieve all records.
4. Displayed employee information.
5. Handled empty database records.

### Step 5: Search Employee by ID

1. Created the `search_employee()` function.
2. Accepted employee ID from the user.
3. Validated the entered ID.
4. Used SQL SELECT with a WHERE condition.
5. Used `fetchone()` to retrieve the matching employee.
6. Displayed the employee details or a not-found message.

### Step 6: Update Employee Details

1. Created the `update_employee()` function.
2. Accepted the employee ID.
3. Checked whether the employee exists.
4. Collected updated employee details.
5. Used SQL UPDATE to modify the record.
6. Handled duplicate email addresses.

### Step 7: Delete Employee

1. Created the `delete_employee()` function.
2. Accepted employee ID.
3. Checked whether the employee exists.
4. Asked for deletion confirmation.
5. Used SQL DELETE to remove the record.
6. Displayed the deletion result.

### Step 8: Search by Department

1. Created the `search_by_department()` function.
2. Accepted department name.
3. Used SQL SELECT with a WHERE condition.
4. Used LOWER() for case-insensitive matching.
5. Displayed matching employee records.

### Step 9: Main Menu Development

1. Created the `main()` function in `main.py`.
2. Imported the database and employee functions.
3. Created a menu using a while loop.
4. Used conditional statements to execute selected operations.
5. Added an exit option.

### Step 10: Manual Testing

Manual testing was performed to verify application functionality.

The testing report is maintained in `tests/test_report.md`.

### Step 11: Automated Testing

1. Imported Python's unittest module.
2. Created automated test cases.
3. Used a temporary database for testing.
4. Tested employee insertion.
5. Tested duplicate email rejection.
6. Tested employee record viewing.
7. Executed tests using unittest discovery.

## 8. How to Run the Project

### Prerequisites

- Python installed.
- Visual Studio Code or another Python-supported editor.
- Git (optional).

### Installation

**Step 1: Clone the repository**

```bash
git clone https://github.com/wtanvi/Employee-Management-System.git
```

**Step 2: Open the project directory**

```bash
cd Employee-Management-System
```

**Step 3: Create a virtual environment**

```bash
python -m venv venv
```

**Step 4: Activate the environment**

```powershell
.\venv\Scripts\Activate.ps1
```

**Step 5: Run the application**

```bash
python main.py
```

The database and employees table are created automatically when the application starts.

## 9. Application Menu

```text
====================================
       EMPLOYEE MANAGEMENT SYSTEM
====================================

1. Add Employee
2. View All Employees
3. Search Employee by ID
4. Update Employee
5. Delete Employee
6. Search by Department
7. Exit

Enter your choice:
```

## 10. Testing

### Manual Testing

Manual testing includes:

- Adding valid employee records.
- Checking duplicate email addresses.
- Viewing employee records.
- Searching existing and invalid employee IDs.
- Updating employee information.
- Deleting employee records.
- Searching by department.
- Checking invalid age, email, phone, and salary inputs.
- Testing invalid menu selections.

Detailed results are recorded in `tests/test_report.md`.

### Automated Testing

Automated tests are implemented using Python's built-in unittest framework.

Run the tests using:

```bash
python -m unittest discover -s tests -v
```

The automated tests use a temporary database to avoid changing actual employee records.

## 11. Version Control Using Git and GitHub

Git and GitHub were used to track development progress and maintain the project source code.

Important Git commands:

**Initialize Git**

```bash
git init
```

**Check project changes**

```bash
git status
```

**Stage files**

```bash
git add .
```

**Commit changes**

```bash
git commit -m "Commit message"
```

**Push changes**

```bash
git push origin main
```

Development changes were committed and pushed to GitHub at different project milestones.

## 12. Learning Outcomes

Through this project, I gained practical experience in:

- Python programming.
- Python functions and modules.
- SQLite database connectivity.
- SQL queries.
- CRUD operations.
- Input validation.
- Regular expressions.
- Exception handling.
- Menu-driven application development.
- Manual testing.
- Automated testing using unittest.
- Git and GitHub version control.

## 13. Future Enhancements

The project can be extended with:

- Employee login and authentication.
- Role-based access for administrators.
- Graphical user interface using Tkinter.
- Employee attendance management.
- Leave management.
- Export employee information to CSV or Excel.
- Salary and payroll management.
- Advanced employee filtering and reporting.

## 14. Conclusion

The Employee Management System demonstrates how Python and SQLite can be used to develop a simple database-driven application.

It provides essential employee record management features through a command-line interface and demonstrates practical knowledge of Python programming, SQL, CRUD operations, input validation, exception handling, and software testing.

**GitHub Repository:**

https://github.com/wtanvi/Employee-Management-System
