#............................................................................................................

# Student Management System using PDBC

#............................................................................................................

import mysql.connector

dbconnect=mysql.connector.connect(
    host='localhost', 
    user="root",
    password="root",   
    database="1281db",  
    port=3306 
)

print("Connected to database successfully!")
mycursor=dbconnect.cursor() 

# mycursor.execute("create table student_info(id int,name varchar(20),marks int,inst_name varchar(20),course varchar(20))")
# dbconnect.commit()
# print("Table created successfully!")

def insert_record(id,name,marks,inst_name,course):
    sql="insert into student_info values(%s,%s,%s,%s,%s)"
    val=(id,name,marks,inst_name,course)
    mycursor.execute(sql,val)
    dbconnect.commit()
    print(" Record inserted successfully!")

def display():
    sql="select * from student_info"
    mycursor.execute(sql)
    print("ID    NAME    MARKS    INST_NAME    COURSE")
    for row in mycursor:
        print(f"{row[0]}    {row[1]}     {row[2]}        {row[3]}         {row[4]}")

def update_record(id,course):
    sql="update student_info set course=%s where id=%s"
    val=(course,id)
    mycursor.execute(sql,val)
    dbconnect.commit()
    print(" Record updated successfully!")

def delete_record(id):
    sql="delete from student_info where id=%s"
    val=(id,)
    mycursor.execute(sql,val)
    dbconnect.commit()
    print(" Record deleted successfully!")    

while True:
    print("1. Insert Record")
    print("2. Display Record")
    print("3. Update Record")
    print("4. Delete Record")
    print("5. Exit")

    choice=int(input("Enter your choice: "))

    if choice==1:
        id=int(input("Enter ID: "))
        name=input("Enter Name: ")
        marks=int(input("Enter Marks: "))
        inst_name=input("Enter Institute Name: ")
        course=input("Enter Course: ")
        insert_record(id,name,marks,inst_name,course)

    elif choice==2:
        display()

    elif choice==3:
        id=int(input("Enter ID to update: "))
        marks=int(input("Enter new course: "))
        update_record(id,marks)

    elif choice==4:
        id=int(input("Enter ID to delete: "))
        delete_record(id)

    elif choice==5:
        print("Exiting...")
        break
    
    else:
        print("Invalid choice! Please try again.")        


#...........................................................................................................
