#........................................................................................................

# Static Method

#..........................................................................................................

class employee:

    company_name="wipro" 

    def __init__(self,id,name,salary):
        self.name=name  
        self.id=id
        self.salary=salary

    def display(self): 
        print(f"ID: {self.id}, Name: {self.name}, Salary: {self.salary} Company Name: {self.company_name}") 


    def bonus(self): 
        bonus=self.salary*10/100  
        total=self.salary+bonus
        print(f"Total Salary: ",total)

    @classmethod   #class method
    def show(cls):
        print("Company Name: ",cls.company_name)

    @staticmethod  #static method
    def addNum(num1,num2):
        result=num1+num2
        print("Addition: ",result)


s1=employee(101,"John",50000)
s1.display() 
s1.bonus()
print(s1.company_name)
print(employee.company_name)
s1.show()  
employee.show()

s1.addNum(100,200)
employee.addNum(300,400)

#........................................................................................................