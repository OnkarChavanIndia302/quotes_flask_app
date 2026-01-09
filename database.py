import sqlite3

def create_db():
    conn=sqlite3.connect("data.db")
    cur=conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS quotes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quote TEXT,
        author TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_data(data):
    conn=sqlite3.connect("data.db")
    cur=conn.cursor()

    for d in data:
        cur.execute(
            "INSERT INTO quotes(quote,author) VALUES(?,?)",
            (d["quote"], d["author"])
        )

    conn.commit()
    conn.close()
