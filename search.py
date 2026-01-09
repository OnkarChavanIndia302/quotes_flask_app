import sqlite3

key=input("Search keyword: ")

conn=sqlite3.connect("data.db")
cur=conn.cursor()

cur.execute("select * from quotes where quote like ?",('%'+key+'%',))
print(cur.fetchall())
