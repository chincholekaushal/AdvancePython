#........................................................................................................

# local variable

#..........................................................................................................

class employee:

    company_name="wipro"  #class variable

    def __init__(self,id,name,salary):
        self.name=name  
        self.id=id
        self.salary=salary

    def display(self): 
        print(f"ID: {self.id}, Name: {self.name}, Salary: {self.salary} Company Name: {self.company_name}") 

#local method

    def bonus(self): 
        bonus=self.salary*10/100   #local variable
        total=self.salary+bonus
        print(f"Total Salary: ",total)


    
s1=employee(101,"John",50000)
s1.display() 
s1.bonus()


#............................................................................................................