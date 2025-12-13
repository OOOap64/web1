import sqlite3 as sql

#connect to SQLite
con = sql.connect('db_web.db')

#Create a Connection
cur = con.cursor()

#Drop users table if already exsist.
cur.execute("DROP TABLE IF EXISTS users")

#Create users table  in db_web database
sql1 ='''CREATE TABLE "Comp" (
	"UID"	INTEGER PRIMARY KEY AUTOINCREMENT,
	"UNAME"	TEXT,
	"PRICE"	INTEGER,
	"VIDEOCARD" TEXT,
	"PROCCESOR" TEXT,
	"MC" TEXT,
	"RAM" TEXT,
	"SSD" TEXT
)'''
cur.execute(sql1)

#commit changes
con.commit()

#close the connection
con.close()