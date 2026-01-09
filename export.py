import sqlite3
import csv

conn=sqlite3.connect("data.db")
cur=conn.cursor()

cur.execute("select * from quotes")
rows=cur.fetchall()

with open("quotes.csv","w",newline="",encoding="utf-8") as f:
    writer=csv.writer(f)
    writer.writerow(["ID","Quote","Author"])
    writer.writerows(rows)

print("CSV exported successfully")

