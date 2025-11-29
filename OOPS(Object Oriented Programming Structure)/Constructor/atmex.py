#................................................................................................

# Create a ATM class having acc_no, name,balance
# deposite(),withdraw(),check_balance()

#................................................................................................

class ATM :
    def __init__(self,acc_no,name,bal):
        self.acc_no=acc_no
        self.name=name
        self.bal=bal
    def deposit(self,amount):
        if amount>0:
            self.bal=self.bal+amount  
        print("Deposited Amount",amount)
        print("Current Balance",self.bal)

    def withdraw(self,wamount):
        if wamount>0 and wamount<self.bal:
            self.bal=self.bal-wamount   
        print("Current Balance : ",self.bal)
    
    def display(self):
        print(f"Account Number :{self.acc_no}  Name :{self.name}  Balance:{self.bal}")

usr1=ATM(123,"sunny",40000)
usr1.display()
usr1.deposit(5000)
usr1.withdraw(2000)
while True:
    print("""Welcome To The ATM
             1.Display Amount
             2.Deposite Amount
             3.Withdraw Amount
             4.Exit """)
    
    ch=int(input("Enter your Choice : "))  
    if ch==1:
     usr1.display()

    elif ch==2: 
        amt=int(input("Enter Amount to be deposited= ")) 
        usr1.deposit(amt)

    elif ch==3:
        wamt=int(input("Enter Amount to be withdraw= "))
        usr1.withdraw(wamt)

    elif ch==4:
        break

    else:
        print("Please enter your valid choice.")    


#................................................................................................