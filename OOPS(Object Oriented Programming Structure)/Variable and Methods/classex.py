
#..........................................................................................................

# Class variable

#..........................................................................................................

class employee:

    company_name="wipro"  #class variable
    def __init__(self,id,name,salary):
        self.name=name  
        self.id=id
        self.salary=salary

    def display(self): 
        print(f"ID: {self.id}, Name: {self.name}, Salary: {self.salary} Company Name: {self.company_name}") 
    
s1=employee(101,"John",50000)
s1.salary=60000
s1.display() 

s2=employee(102,"Doe",55000)
s2.display()

#........................................................................................................