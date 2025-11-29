#........................................................................................

# Single inheritance example
# Using constructor


class TKA:
    def __init__(self,batch_no,course):
        self.batch_no=batch_no
        self.course=course

class student(TKA):
    def __init__(self,batch_no,course,roll_no,name,marks):
        super().__init__(batch_no,course)
        self.roll_no=roll_no
        self.name=name
        self.marks=marks

    def display(self):
        print(f"Batch no:{self.batch_no} Course:{self.course} Roll no:{self.roll_no} Name:{self.name} Marks:{self.marks}")

obj=student(1281,"Python",48,"Ankush",95)
obj.display()

#...............................................................................................

class Bank:
    def __init__(self,bank_name,address):
        self.bank_name=bank_name
        self.address=address

class customer(Bank):
    def __init__(self,bank_name,address,name,acc_no,balance):
        super().__init__(bank_name,address)
        self.name=name 
        self.acc_no=acc_no
        self.balance=balance

    def display(self):
        print(f"Bank_name: {self.bank_name} Address: {self.address} Name:{self.name} Acc no: {self.acc_no} Balance: {self.balance}") 

obj=customer("SBI","pune","Kaushal",12344567,500000) 
obj.display()

#................................................................................................