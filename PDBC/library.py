#..................................................................................................................

# Library management System using PDBC

#..................................................................................................................

import mysql.connector
from datetime import date
dbconnect=mysql.connector.connect(
    host='localhost',      
    user="root",
    password="root",
    database="1281db",
    port=3306
)

print("Connected to database successfully!")

mycursor=dbconnect.cursor()

# mycursor.execute("create table library_information(id int primary key,ISBN int,Book_name varchar(20),Author varchar(20),Qty int,Price int)")
# dbconnect.commit()
# print("library Information Table created successfully!")

# mycursor.execute("create table library_member(member_id int primary key,member_name varchar(20),email_id varchar(20))")
# dbconnect.commit()
# print("Member Table created successfully...")

# mycursor.execute("""create table borrow_information(borrow_id int primary key auto_increment,member_id int,book_id int,borrow_date date,return_date date,foreign key(member_id) references library_member(member_id),foreign key(book_id) references library_information(Id))""")
# dbconnect.commit()
# print("Borrow Information Table Created Successfully...")


def add_books(id,ISBN,Book_name,Author,Qty,Price):
   sql="insert into library_information values(%s,%s,%s,%s,%s,%s)" 
   val=(id,ISBN,Book_name,Author,Qty,Price)
   mycursor.execute(sql,val)
   dbconnect.commit()
   print("Books Added Successfully....")

def display():
    sql="select *from library_information"
    mycursor.execute(sql)
    print("ID   ISBN   BOOK_NAME   Author   Quntity    Price")
    for row in mycursor:
        print(f"{row[0]}    {row[1]}    {row[2]}     {row[3]}    {row[4]}   {row[5]}")

def remove_books(book_id):
    sql="delete from library_information where id=%s"
    val=(book_id,)
    mycursor.execute(sql,val)
    dbconnect.commit()
    print("Books Remove Successfully....")

def search_book(book_name):
    sql="select * from library_information where book_name like %s"
    val=("%"+ book_name + "%",)   
    mycursor.execute(sql,val)
    result=mycursor.fetchall()
    if result:
        print("ID   ISBN   BOOK_NAME   Author   Quantity   Price")
        for row in result:
            print(f"{row[0]}    {row[1]}    {row[2]}     {row[3]}    {row[4]}   {row[5]}")
            print("Book Search Successfully.....") 
    else:
        print("No book found!")


def list_all_available_books(book_name):
    sql="select * from library_information where book_name like %s"
    val=("%"+ book_name + "%",)   
    mycursor.execute(sql,val)
    result=mycursor.fetchall()
    if result:
        print("ID   ISBN   BOOK_NAME   Author   Quantity   Price")
        for row in result:
            print(f"{row[0]}    {row[1]}    {row[2]}     {row[3]}    {row[4]}   {row[5]}")
        print("Books listed successfully.....")
    else:
        print("No books available in library.")

def update_book(book_id,new_qty,new_price):
    sql="update library_information set Qty=%s, Price=%s where Id=%s"
    val=(new_qty,new_price,book_id)
    mycursor.execute(sql,val)
    dbconnect.commit()
    print("Book details updated successfully!")


def add_member(member_id,member_name,email_id):
    sql="insert into library_member values(%s,%s,%s)"
    val=(member_id,member_name,email_id)
    mycursor.execute(sql,val)
    dbconnect.commit()
    print("Member added successfully!")

def remove_member(member_id):
    sql="delete from library_member where member_id=%s"
    val=(member_id,)
    mycursor.execute(sql,val)
    dbconnect.commit()
    print("Member removed successfully!")


def borrow_member(member_id,book_id):
    # check book availability
    mycursor.execute("select Qty from library_information where Id=%s",(book_id,))
    result=mycursor.fetchone()
    if result and result[0] > 0:
        # insert borrow record without borrow_id (auto increment होगा)
        sql="insert into borrow_information(member_id,2book_id,borrow_date,return_date) values(%s,%s,%s,%s)"
        val=(member_id,book_id,date.today(),None)
        mycursor.execute(sql,val)
        # reduce quantity
        mycursor.execute("update library_information set Qty=Qty-1 where Id=%s",(book_id,))
        dbconnect.commit()
        print("Book borrowed successfully!")
    else:
        print("Book not available!")


def return_member(borrow_id):
    # get book id
    mycursor.execute("select book_id from borrow_information where borrow_id=%s",(borrow_id,))
    result=mycursor.fetchone()
    if result:
        book_id=result[0]
        # update return date
        mycursor.execute("update borrow_information set return_date=%s where borrow_id=%s",(date.today(),borrow_id))
        # increase stock
        mycursor.execute("update library_information set Qty=Qty+1 where Id=%s",(book_id,))
        dbconnect.commit()
        print("Book returned successfully!")
    else:
        print("Invalid borrow id!")


def list_borrowed_books():
    sql="""select b.borrow_id, m.member_name, l.Book_name, b.borrow_date, b.return_date from borrow_information b join library_member m on b.member_id = m.member_id join library_information l on b.book_id = l.Id"""
    mycursor.execute(sql)
    result=mycursor.fetchall()
    if result:
        print("BORROW_ID   MEMBER   BOOK_NAME        BORROW_DATE   RETURN_DATE")
        for row in result:
            print(f"{row[0]}         {row[1]}      {row[2]}     {row[3]}   {row[4]}")
    else:
        print("No borrowed books.")


def borrowed_by_member(member_id): 
    sql="""select b.borrow_id,l.Book_name,b.borrow_date,b.return_date from borrow_information b join library_information l on b.book_id = l.Id where b.member_id=%s""" 
    mycursor.execute(sql,(member_id,))
    result=mycursor.fetchall()
    if result: 
        print("BORROW_ID  BOOK_NAME  BORROW_DATE  RETURN_DATE")
        for row in result: 
          print(f"{row[0]}   {row[1]}   {row[2]}   {row[3]}")
        else:
         print("This member has not borrowed any books.")


def check_book_availability(book_id):
    sql="select Book_name, Qty from library_information where Id=%s"
    mycursor.execute(sql,(book_id,))
    result=mycursor.fetchone() 
    if result: 
        print(f"Book: {result[0]}, Available Quantity: {result[1]}")
    else: 
        print("Book not found!")


def count_summary():
    mycursor.execute("select count(*) from library_information") 
    total_books=mycursor.fetchone()[0] 
     
    mycursor.execute("select count(*) from library_member") 
    total_members=mycursor.fetchone()[0] 
     
    mycursor.execute("select count(*) from borrow_information where return_date is null") 
    borrowed_books=mycursor.fetchone()[0] 
    
    print(f"📚 Total Books: {total_books}") 
    print(f"👤 Total Members: {total_members}")
    print(f"📕 Currently Borrowed Books: {borrowed_books}")


while True:
    print("""Library Management System :-
              1.Add Books
              2.Display Books
              3.Remove Books
              4.Search Books
              5.List All Available Books
              6.Update Book Details
              7.Add Members 
              8.Remove Members
              9.Borrow Members
              10.Return Members
              11.List Borrow Books
              12.Book Borrow By A Members
              13.Check Book Availability
              14.Check Summary
              15.Exiting """)
    
    ch=int(input("Enter your choice= "))

    if ch==1:
        id=int(input("Enter Id= "))
        isbn=int(input("Enter Book ISBN= "))
        book=input("Enter Book Name= ")
        author=input("Enetr Author Name= ")
        qty=int(input("Enter Book Quntity= "))
        price=int(input("Enter Book Price= "))
        add_books(id,isbn,book,author,qty,price)
    
    elif ch==2:
        display()

    elif ch==3:
         book_id=int(input("Enter Book Id To Remove= "))
         remove_books(book_id)

    elif ch==4:
        book_name=input("Enter Book Name To Search= ")
        search_book(book_name)

    elif ch==5:
        book_name=input("Enter Book Name To List= ")
        list_all_available_books(book_name)

    elif ch==6:
        book_id=int(input("Enter Book Id To Update= "))
        qty=int(input("Enter New Quantity= "))
        price=int(input("Enter New Price= "))
        update_book(book_id,qty,price)

    elif ch==7:
        member_id=int(input("Enter Member Id= "))
        name=input("Enter Member Name= ")
        email_id=input("Enter Member Email_id= ")
        add_member(member_id,name,email_id)       

    elif ch==8:
        member_id=int(input("Enter Member Id To Remove= "))
        remove_member(member_id)

    elif ch==9:
        member_id=int(input("Enter Member Id= "))
        book_id=int(input("Enter Book Id= "))
        borrow_member(member_id,book_id)

    elif ch==10:
        borrow_id=int(input("Enter Borrow Id= "))
        return_member(borrow_id)

    elif ch==11:
        list_borrowed_books()   
    
    elif ch==12:
        member_id=int(input("Enter Member Id: "))
        borrowed_by_member(member_id)

    elif ch==13:
        book_id=int(input("Enter Book Id: "))
        check_book_availability(book_id)

    elif ch==14:
        count_summary() 

    elif ch==15:
        print("Exiting Library Management System....")
        break

    else:
        print("Invalid choice ! Please try again...")

#..................................................................................................................        