import sqlite3

def get_connection():

    conn = sqlite3.connect(
        "resume_analyzer.db"
    )

    return conn