import sqlite3

conn = sqlite3.connect("resume_analyzer.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reports(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    ats_score INTEGER,
    readiness TEXT
)
""")

conn.commit()
conn.close()

print("Database Created Successfully")