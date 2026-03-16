import sqlite3

DB = "upsc.db"

def connect():
    return sqlite3.connect(DB)

def init():

    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS events(
        id INTEGER PRIMARY KEY,
        date TEXT,
        subject TEXT,
        title TEXT,
        content TEXT,
        minutes INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS answers(
        id INTEGER PRIMARY KEY,
        question TEXT,
        answer TEXT,
        score REAL,
        feedback TEXT,
        date TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_event(e):
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO events(date,subject,title,content,minutes)
    VALUES(?,?,?,?,?)
    """, e)

    conn.commit()
    conn.close()

def fetch_events():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM events ORDER BY date")
    data = cur.fetchall()
    conn.close()
    return data