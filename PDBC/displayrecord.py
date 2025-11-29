#...........................................................................................................

import mysql.connector

dbconnect=mysql.connector.connect(
    host='localhost', 
    user="root",     
    password="root",   
    database="1281db", 
    port=3306 
)

mycursor=dbconnect.cursor()
print("Connected to database successfully!")
mycursor.execute("select * from product")

#...............................................................................................................

print("ID    NAME    QTY    PRICE")

for row in mycursor:
    print(f"{row[0]}    {row[1]}    {row[2]}    {row[3]}")


mycursor.execute("select * from product where id=1") 
print("ID    NAME    QTY    PRICE")

for row in mycursor:
    print(f"{row[0]}    {row[1]}    {row[2]}    {row[3]}")

#...............................................................................................................
