#............................................................................................

# Single inheritance example

#............................................................................................

# Without using inheritance

class parent:
  def property(self):
        print("farm and home")

class child: 
    def property(self):
        print("BMW car and gold and bunglow")

p=parent()
p.property()              

c=child()
c.property()


#.............................................................................................

# Using inheritance  :- Run time polymorphism

class parent:
  def property(self):
        print("farm and home")

class child(parent):    #method overriding
    def property(self):
        print("BMW car and gold and bunglow")

c=child()
c.property()

#................................................................................................

# super() keyword :- to access parent class variable and method and constructor in child class

class parent:
  def property(self):
        print("farm and home")

class child(parent):   
    def property(self):
        super().property()
        print("BMW car and gold and bunglow")

c=child()
c.property()

#.................................................................................................

