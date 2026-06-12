import sqlite3

conn = sqlite3.connect("resume.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reports(
id INTEGER PRIMARY KEY AUTOINCREMENT,
ats_score INTEGER,
jd_match INTEGER,
feedback TEXT
)
""")

conn.commit()
conn.close()