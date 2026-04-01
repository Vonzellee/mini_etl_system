import csv
import sqlite3  # or use Django ORM
from pathlib import Path

DB_FILE = "db.sqlite3"

def run_etl():
    csv_file = Path("students.csv")

    if not csv_file.exists():
        print("CSV file not found!")
        return

    # Step 1: Extract
    with open(csv_file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        data = list(reader)

    # Step 2: Transform (handle missing values)
    for row in data:
        if not row['name']:
            row['name'] = 'Unknown'
        if not row['course']:
            row['course'] = 'Undeclared'

    # Step 3: Load into DB
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # Create table if not exists
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students_reporting (
            id INTEGER PRIMARY KEY,
            name TEXT,
            course TEXT
        )
    ''')

    # Insert data
    for row in data:
        cursor.execute('''
            INSERT OR REPLACE INTO students_reporting (id, name, course)
            VALUES (?, ?, ?)
        ''', (row['id'], row['name'], row['course']))

    conn.commit()
    conn.close()

    print("ETL Completed!")