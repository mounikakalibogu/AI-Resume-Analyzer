import sqlite3

def save_report(name, email, ats_score, readiness):

    conn = sqlite3.connect("resume_analyzer.db")

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO reports
    (name,email,ats_score,readiness)
    VALUES (?,?,?,?)
    """,
    (
        name,
        email,
        ats_score,
        readiness
    ))

    conn.commit()
    conn.close()