import sqlite3

conn = sqlite3.connect('student_portal.db')
cursor = conn.cursor()

cursor.execute('''
INSERT OR IGNORE INTO students(name, phone_number, balance,results)
               VALUES (?, ?, ?, ?)
               ''', ("John Doe", "+254700000000", 3000, "Math: A, English: B"))

conn.commit()
conn.close()
print("✅ Test students added successfully!")