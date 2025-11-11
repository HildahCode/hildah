import sqlite3

conn = sqlite3.connect('student_portal.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS students(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               phone_number TEXT UNIQUE NOT NULL,
               balance REAL DEFAULT 0,
               results TEXT DEFAULT ''
               )
               ''')

conn.commit()
conn.close()
print("✅ Database and table created successfully!")