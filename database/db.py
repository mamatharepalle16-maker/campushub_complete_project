import sqlite3
from pathlib import Path
from datetime import datetime
DB_PATH=Path(__file__).resolve().parent.parent/"campus.db"

def get_connection():
    conn=sqlite3.connect(DB_PATH); conn.row_factory=sqlite3.Row; return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS assignments(
        id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT NOT NULL,course TEXT NOT NULL,
        due_date TEXT NOT NULL,status TEXT NOT NULL DEFAULT 'Pending')""")
        conn.execute("""CREATE TABLE IF NOT EXISTS announcements(
        id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT NOT NULL,category TEXT NOT NULL,
        message TEXT NOT NULL,created_at TEXT NOT NULL)""")
        if conn.execute("SELECT COUNT(*) FROM announcements").fetchone()[0]==0:
            now=datetime.now().strftime("%Y-%m-%d %H:%M")
            conn.executemany("INSERT INTO announcements(title,category,message,created_at) VALUES(?,?,?,?)",[
            ("Library hours (sample)","General","Demo notice. Check the official library source for current hours.",now),
            ("Project showcase (sample)","Events","Demo notice. Replace with a verified event listing.",now)])

def list_assignments():
    with get_connection() as c: return [dict(r) for r in c.execute("SELECT * FROM assignments ORDER BY due_date,id")]
def add_assignment(title,course,due):
    with get_connection() as c: c.execute("INSERT INTO assignments(title,course,due_date) VALUES(?,?,?)",(title,course,due))
def update_assignment(i,status):
    with get_connection() as c: c.execute("UPDATE assignments SET status=? WHERE id=?",(status,i))
def delete_assignment(i):
    with get_connection() as c: c.execute("DELETE FROM assignments WHERE id=?",(i,))
def list_announcements():
    with get_connection() as c: return [dict(r) for r in c.execute("SELECT * FROM announcements ORDER BY id DESC")]
def add_announcement(title,category,message):
    now=datetime.now().strftime("%Y-%m-%d %H:%M")
    with get_connection() as c: c.execute("INSERT INTO announcements(title,category,message,created_at) VALUES(?,?,?,?)",(title,category,message,now))
