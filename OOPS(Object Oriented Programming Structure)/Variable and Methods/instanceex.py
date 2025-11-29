#................................................................................................

# Instance variable and instance method

#.................................................................................................

class employee:
    def __init__(self,id,name,salary):
        self.name=name   #instance variable
        self.id=id
        self.salary=salary

    def display(self):  #instance method
        print(f"ID: {self.id}, Name: {self.name}, Salary: {self.salary}")
    
s1=employee(101,"John",50000)
s1.salary=60000
s1.display() 

s2=employee(102,"Doe",55000)
s2.display()

#........................................................................................................