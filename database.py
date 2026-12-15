
import sqlite3
from pathlib import Path

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent

# Create database folder path
DATABASE_DIR = BASE_DIR / "database"

# Create database file path
DATABASE_PATH = DATABASE_DIR / "employees.db"


# Function to connect to database
def connect_db():
    DATABASE_DIR.mkdir(exist_ok=True)

    conn = sqlite3.connect(DATABASE_PATH)

    return conn


# Function to create employees table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL CHECK(age BETWEEN 1 AND 120),
            gender TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT NOT NULL,
            department TEXT NOT NULL,
            designation TEXT NOT NULL,
            salary REAL NOT NULL CHECK(salary >= 0),
            joining_date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

    print("Employee database and table created successfully!")


if __name__ == "__main__":
    create_table()
