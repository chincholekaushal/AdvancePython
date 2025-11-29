#........................................................................................................

# Python Database Connectivity (PDBC) with MySQL

#........................................................................................................

import mysql.connector

# Connect to MySQL server

dbconnect=mysql.connector.connect(
    host='localhost',  # or "127.0.0.1"
    user="root",       # your MySQL username
    password="root",   # your MySQL password
    database="1281db", # your database name
    port=3306        # default port is 3306
)

print("Connected to database successfully!")

#.......................................................................................................

#cursor() - gives a cursor object to execute SQL queries

mycursor=dbconnect.cursor()

# mycursor.execute("create table product(id int,name varchar(20),qty int,price int)")
# dbconnect.commit()
# print("Table created successfully!")

#......................................................................................................

#insert record

# mycursor.execute("insert into product values(1,'laptop',15,50000)")
# dbconnect.commit()
# print(" Record inserted successfully!")

#.......................................................................................................

# Multiple record inserted

# mycursor.execute("insert into product values(2,'mobile',10,20000),(3,'tv',5,34000)")
# dbconnect.commit()
# print(" Record inserted successfully!")

#.......................................................................................................

#delete record

# mycursor.execute("delete from product where id=3")
# dbconnect.commit()
# print(" Record deleted successfully!")

#.......................................................................................................

#update record

# mycursor.execute("update product set qty=20 where id=1")
# dbconnect.commit()
# print(" Record updated successfully!")

#.......................................................................................................

