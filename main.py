
from database import create_table

from employee import (
    add_employee,
    view_employees,
    search_employee,
    update_employee,
    delete_employee,
    search_by_department
)


def main():

    create_table()

    while True:

        print("\n====================================")
        print("       EMPLOYEE MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee by ID")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Search by Department")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            search_employee()

        elif choice == "4":
            update_employee()

        elif choice == "5":
            delete_employee()

        elif choice == "6":
            search_by_department()

        elif choice == "7":
            print("\nThank you for using Employee Management System!")
            break

        else:
            print("\nInvalid choice! Please select between 1 and 7.")


if __name__ == "__main__":
    main()
