#.....................................................................................................

# Decorator :- It is a function that takes another function as input add some extra functionality to 
#              it without modifying its original code,and return a new function

#......................................................................................................

def deco(fun):
    def inner():
        fun()
        print("Hello World")
        print("Hello World")
    return inner

@deco 
def printer():
    print("Hello World")
    print("Hello World")
    print("Hello World")

printer()

#.....................................................................................................

#1) To calculate addition of 3 numbers without modifying the original function

def deco(fun):
    def inner():
        result=fun()
        n3=int(input("Enter n3= "))
        return result+n3
    return inner

@deco
def sum():
    n1=int(input("Enter n1= "))
    n2=int(input("Enter n2= "))
    total=n1+n2
    return total

print(sum())

#......................................................................................................

#2) To calculate multiplication of 3 numbers without modifying the original function

def deco(fun):
    def inner():
        result=fun()
        n3=int(input("Enter n3= "))
        return result*n3
    return inner

@deco
def mul():
    n1=int(input("Enter n1= "))
    n2=int(input("Enter n2= "))
    total=n1*n2
    return total

print(mul())

#..........................................................................................................

#3) Accept first name and lastname---decorator function ----concatinate---uppercase

def uppercase(fun):
    def inner(firstname,lastname):
        fullname=fun(firstname,lastname)
        return fullname.upper()
    return inner

@uppercase
def concat_names(firstname,lastname):
    return firstname + " " + lastname

firstname="john"
lastname="deo"

result=concat_names(firstname,lastname)
print(result)

#............................................................................................................


