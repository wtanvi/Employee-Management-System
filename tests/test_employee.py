
import unittest
import tempfile
import sqlite3
import io
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout

import database
import employee


class EmployeeManagementTests(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.old_database_path = database.DATABASE_PATH
        self.old_database_dir = database.DATABASE_DIR

        database.DATABASE_DIR = Path(self.temp_dir.name)
        database.DATABASE_PATH = (
            Path(self.temp_dir.name) / "test_employees.db"
        )

        database.create_table()

    def tearDown(self):

        database.DATABASE_PATH = self.old_database_path
        database.DATABASE_DIR = self.old_database_dir

        self.temp_dir.cleanup()

    def test_add_employee(self):

        inputs = [
            "Rahul Sharma",
            "25",
            "Male",
            "rahul@gmail.com",
            "9876543210",
            "IT",
            "Python Developer",
            "35000",
            "2026-12-16"
        ]

        with patch("builtins.input", side_effect=inputs):
            output = io.StringIO()

            with redirect_stdout(output):
                employee.add_employee()

        conn = database.connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT name FROM employees WHERE email = ?",
            ("rahul@gmail.com",)
        )

        result = cursor.fetchone()
        conn.close()

        self.assertIsNotNone(result)
        self.assertEqual(result[0], "Rahul Sharma")

    def test_duplicate_email(self):

        conn = database.connect_db()

        conn.execute("""
            INSERT INTO employees
            (name, age, gender, email, phone, department,
             designation, salary, joining_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            "Rahul Sharma", 25, "Male", "rahul@gmail.com",
            "9876543210", "IT", "Developer", 35000,
            "2026-12-16"
        ))

        conn.commit()
        conn.close()

        inputs = [
            "Priya Patil",
            "24",
            "Female",
            "rahul@gmail.com",
            "9876543211",
            "HR",
            "HR Executive",
            "30000",
            "2026-12-16"
        ]

        with patch("builtins.input", side_effect=inputs):
            output = io.StringIO()

            with redirect_stdout(output):
                employee.add_employee()

        self.assertIn(
            "already exists",
            output.getvalue()
        )

    def test_view_employees(self):

        conn = database.connect_db()

        conn.execute("""
            INSERT INTO employees
            (name, age, gender, email, phone, department,
             designation, salary, joining_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            "Amit Kumar", 26, "Male", "amit@gmail.com",
            "9876543212", "Finance", "Accountant", 32000,
            "2026-12-16"
        ))

        conn.commit()
        conn.close()

        output = io.StringIO()

        with redirect_stdout(output):
            employee.view_employees()

        self.assertIn("Amit Kumar", output.getvalue())


if __name__ == "__main__":
    unittest.main()
