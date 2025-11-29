#.........................................................................................

#map()-----
#syntax-  varname= map(lambda arg:exp ,iterable)
#print(varname)

#...............................................................

#1) To display square of 1 to 5 no

l=[1,2,3,4,5]
sq=list(map(lambda s : s**2,l))
print(sq)

#.................................................................

#2) To display cube of 1 to 5 no

l=[1,2,3,4,5]
cu=list(map(lambda s : s**3,l))
print(cu)

#................................................................

#3) To convert name to uppercase

name=["john","blake","martin","tigher"]
upper=list(map(lambda n: n.upper(),name))
print(upper)

#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''

#4) to calculate length of string

length=list(map(lambda s: len(s),name))
print(length)

#...............................................................

#5) To increase marks by 5

marks=[35,67,80,56,65]
increase=list(map(lambda x: x+5,marks))
print(increase)

#...............................................................

#6) To incerase salary by 10000

emp={"john":34000,"blake":50000,"martin":67000,"tiger":23000}
inc=list(map(lambda s: s+10000,emp.values()))
print(inc)


inc1=dict(map(lambda s : (s[0],s[1]+10000),emp.items()))
print(inc1)


#..............................................................

#7) To decrease marks by 5

student={"john":45,"blake":50,"martin":67,"tiger":88}
decr=dict(map(lambda s: (s[0],s[1]-5),student.items()))
print(decr)

#.................................................................

#8) To discount product price by 25%

product={"mobile":25000,"laptop":56000,"tv":45000,"ac":23000}
discounte=dict(map(lambda p: (p[0],p[1]-p[1]*25/100),product.items()))
print(discounte)

#..................................................................

#9) Check palindrome in a list
#task: return true for words that are palindrome,otherwise false

words=["madam","racecar","python","level"]
palindrome=list(map(lambda words : words==words[::-1],words))
print(palindrome)

#....................................................................

#10) Add two lists elements-wise
#task-give two lists of the same length ,return a list where each element is the sum of elements from the same position

a=[1,2,3]
b=[4,5,6]
result=list(map(lambda a,b : a+b,a,b))
print(result)

#...........................................................................

#11) Combine first and last names 
#task-combine two list of first and last names to full names

first_name=["John","Jane","Alice"]
last_name=["Doe","Smith","Wonderland"]
full_names=list(map(lambda f , l: f + " " + l ,first_name,last_name))
print(full_names)


#.............................................................................