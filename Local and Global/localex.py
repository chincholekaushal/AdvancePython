#...............................................................................

a=20
b=10  # global variable
def f1():
    a=5
    b=6 #local variable
    c=a+b
    print(c)

def f2():
    c=a-b
    print(c)

f1()
f2()    

#.................................................................................


print("We are in global scope")
x=100
y=200

def f1():
    a=50
    b=60
    print("We are in local scope")
    print(a,b)

print(x,y)
f1()


#.....................................................................................


print("We are in global scope")
x=100
y=200

def f1():
    a=50
    b=60
    print("We are in local scope")
    print(a,b)
    print(x,y)

f1()


#......................................................................................


print("We are in global scope")
x=100
y=200

def f1():
    a=50
    b=60
    global x
    x=x+10
    print(x)

f1()


#.......................................................................................