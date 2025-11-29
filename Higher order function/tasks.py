#..........................................................................................................

#1) Write a python program to find the sum of squares of even numbers from a list of integers 
# using functional programming concepts.
# Input:
# A list of  integers[1,2,3,4,5,6,7,8,9,10]
# Output:
# The sum of squares of even numbers 220


from functools import reduce

numbers=[1,2,3,4,5,6,7,8,9,10]
result=reduce(lambda a,b : a+b,
                map(lambda x : x**2,
                    filter(lambda x : x%2==0,numbers)))

print("The sum of squares of even numbers is= ",result) 


#.............................................................................................................


#2) Given a list of integers,Write a python program to calculate the product of all the elements in the list using functional programming concepts.
# Input
# A list of integers[1,2,3,4,5]
# Output:
# The product of all the elements in the list 120.


from functools import reduce

numbers=[1,2,3,4,5]
product=reduce(lambda x,y : x*y,numbers)
print("The product of all the elements in the list= ",product)


#...............................................................................................................


#3) Given a list of strings,write a python program to filter strings with length greater than 6 using
# functional programming concepts.
# Input :
# A list of strings["apple","banana","cherry","mango","grapes"]
# Output:
# A list containing strings with length greater than 6 ['banana','cherry','grapes']


fruits=["apple","banana","cherry","mango","grapes"]
result=list(filter(lambda s : len(s)>=6,fruits))
print(result) 

#.................................................................................................................


#4) Write a python program to filter odd numbers from a list of integers using functional programming concepts.
# Input:
# A list of integers[1,2,3,4,5,6,7,8,9,10]
# Output:
# A list containing only the odd numbers[1,3,5,7,9]

numbers=[1,2,3,4,5,6,7,8,9,10]
result=list(filter(lambda x : x%2!=0,numbers))
print(result) 


#..................................................................................................................


#5) Given a list of strings,write a python program to convert each string to uppercase  using functional programming concepts.
# Input:
# A list of strings["apple","banana","cherry"]
# Output:
# A list containing the uppercase versions of the strings["Apple","BANANA","CHERRY"]

fruits=["apple","banana","cherry"]
result=list(map(lambda x : x.upper(),fruits))
print(result) 


#...................................................................................................................


#6) You are given a list of numbers.Write a python programming calculate the cube of each number in the list using functional programming concepts.

numbers=[1,2,3,4,5]
result=list(map(lambda x : x**3,numbers))
print(result)


#....................................................................................................................


#7) You are given a list of numbers.Write a python programming  to calculate square of even numbers and cube of odd numbers using functional programming language

numbers=[1,2,3,4,5,6]
result=list(map(lambda x : x**2 if x%2==0 else x**3,numbers))
print(result) 


#....................................................................................................................


#8) Write a python program to display list of pass students 

student={"john":56,"blake":78,"martin":23,"tiger":18}
passed=list(filter(lambda name : student[name]>=40,student))
print(passed)


#......................................................................................................................


#9) Write a python program to display employee whose salary is greater than 40000  and  to perform sum of salary 

employees={"john":35000,"blake":48000,"martin":56000,"tiger":25000}

salary=list(filter(lambda name : employees[name]>40000,employees))
print("Employees with salary greater than 40000= ",salary)

from functools import reduce

total=reduce(lambda a,b : a+b,employees.values())
print("Sum of all salaries= ",total)


#.......................................................................................................................


#10) Write a python program to display employee who lives in pune city

employee={'priti':'pune','nisha':'mumbai','anuja':'nagpur','komal':'pune'}
pune=list(filter(lambda name : employee[name].lower()=='pune',employee))
print("Employees in Pune= ",pune)


#......................................................................................................................