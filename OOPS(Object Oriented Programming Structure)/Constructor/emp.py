#...........................................................................

# Create a empolyee id name salary

#...........................................................................

class emp:
    def __init__(self,id_no,emp_name,emp_salary):
        self.id_no=id_no
        self.emp_name=emp_name
        self.emp_salary=emp_salary

obj1=emp(101,"kaushal",45000)
print(obj1.id_no)
print(obj1.emp_name)
print(obj1.emp_salary)  

obj2=emp(102,"sunny",45000)
print(obj2.id_no)
print(obj2.emp_name)
print(obj2.emp_salary)


#.............................................................................

# Display()---------

#............................................................................

class emp:
    def __init__(self,id_no,emp_name,emp_salary):
        self.id_no=id_no
        self.emp_name=emp_name
        self.emp_salary=emp_salary

    def display(self):
        print(f"id ={self.id_no} name={self.emp_name} sal={self.emp_salary}")

emp1=emp(1,"kaushal",33000)
emp1.display() 

emp2=emp(2,"sunny",44000)
emp2.display()    

emp3=emp(3,"ketan",55000)
emp3.display()  

emp4=emp(4,"chetan",66000)
emp4.display()  

emp5=emp(5,"dhruv",77000)
emp5.display()    

#.....................................................................................