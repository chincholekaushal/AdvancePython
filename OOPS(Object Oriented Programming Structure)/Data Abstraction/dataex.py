#........................................................................................................

# Data Abstraction 

#........................................................................................................

from abc import ABC , abstractmethod

class student(ABC):

    def details(self):  #non-abstract method
        print("Hello Students")

    @abstractmethod
    def show(self):  #decorator  #abstract method
        pass    

class TKA(student):
    def show(self):
     print("Hello Students of TKA") 

t=TKA()
t.details()           
t.show()

#........................................................................................................