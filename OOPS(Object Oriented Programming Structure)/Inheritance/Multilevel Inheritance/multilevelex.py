#.............................................................................................

# Multilevel inheritance

#..........................................................................................

class vehicle:
    def __init__(self,model_no):
        self.model_no=model_no

class bike(vehicle):
    def __init__(self,model_no,bike_name,engine_cc):
        super().__init__(model_no)  
        self.bike_name=bike_name
        self.engine_cc=engine_cc

class car(bike):
    def __init__(self,model_no,bike_name,engine_cc,car_name,car_price,fuel_type):
        super().__init__(model_no,bike_name,engine_cc)
        self.car_name=car_name
        self.car_price=car_price
        self.fuel_type=fuel_type

    def display(self):
        print(f"""Model no: {self.model_no} Bike Name: {self.bike_name} Engine cc: {self.engine_cc} Car Name: {self.car_name} Car Price: {self.car_price} Fuel Type: {self.fuel_type}""")

c=car(2025,"KTM",250,"BMW",5000000,"Diesel") 
c.display()  

#................................................................................................

class company:
    def __init__(self,com_name,location):
        self.com_name=com_name
        self.location=location

class manager(company):
    def __init__(self,com_name,location,mang_name,dept):
        super().__init__(com_name,location)
        self.mang_name=mang_name
        self.dept=dept

class worker(manager):
    def __init__(self,com_name,location,mang_name,dept,work_name,salary):
        super().__init__(com_name,location,mang_name,dept)
        self.work_name=work_name
        self.salary=salary

    def display(self):
        print(f"""Company Name: {self.com_name} Location: {self.location} Manager Name: {self.mang_name} Department: {self.dept}
               Worker Name: {self.work_name} Salary: {self.salary}""") 

w=worker("TCS","Pune","Ramesh","IT","Suresh",50000)
w.display() 

#................................................................................................