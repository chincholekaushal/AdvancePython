#................................................................................

#syntax :-

# varname=lambda arguments:expression

add=lambda a=20,b=20 : a+b
print(add())

#..................................................................................

#1) To perform square of given no

# def square():
#     n=3
#     sq=n*n #n**2  sq=9
#     print(sq)

# square()

#..................................................................................

# using lamda function 

square=lambda n=3 : n**2
print(square())

#....................................................................................

#2) To perform cube of given no using normal function and lambda function 

# def cube():
#     n=int(input("Enter n= "))
#     c=n**3
#     print("cube=",c)

# cube()

#......................................................................................

# using lambda function

cube=lambda n=int(input("Enter n= "))  : n**3
print(cube())

#.......................................................................................

#3) To calcluate area of rectangle

area=lambda l=4,b=5 :l*b
print("area of rectangle= ",area())

#........................................................................................

#4) To calcluate area of circle

area=lambda r=int(input("Enter r= ")) : 3.14*r*r
print("area of circle=",area())

#.........................................................................................

#5) To calculate simple intrest

intrest=lambda p=4000,n=5,r=8 : (p*n*r)/100
print("simple intrest=",intrest())

#.........................................................................................

#6) To convert string into uppercase

upr=lambda s="hello word" :s.upper()
print(upr())

#.........................................................................................

#7) .To calculate length of the string 

length=lambda s="kiran" :len(s)
print("length of the string=",length())

#........................................................................................

#8) .To extract digits only
                                            
digit=lambda str="admin123" : [i for i in str if i.isdigit() ]
print(digit())

#.......................................................................................

#9) To extract only alphabets 

al=lambda str="admin123" :[i for i in str if i.isalpha()]
print(al()) 

#..........................................................................................

#10) Check if a number is even

even=lambda n=10 : n%2==0
print("Is even? =",even()) 

#..........................................................................................

#11) Multiply if a three number

mul=lambda x=2,y=4,z=6 : x*y*z
print(mul())

#...........................................................................................

#12) reverse a string

reverse=lambda s="python learning": s[::-1]
print(reverse())

#............................................................................................

#13) To perform add,sub,mul,div

cal=lambda x=30,y=2 :(x+y,x-y,x*y,x/y)
print(cal())

#.............................................................................................


