#................................................................................

#1) Convert a list of integers to their squares using map().

numbers=[1, 2, 3, 4, 5]
squares=list(map(lambda x:x**2,numbers))
print("Squares: ",squares)

#................................................................................

#2) Convert a list of string numbers to actual integers using map().

str= ["10","20","30","40"]
int= list(map(int,str))
print("Converted integers: ",int)

#................................................................................

#3) Capitalize all the words in a list using map().

# words = ["apple","banana","cherry"]
# capitalized_words=list(map(str.capitalize,words))
# print("Capitalized Words: ",capitalized_words)

#.................................................................................

#4) Convert a list of temperatures in Celsius to Fahrenheit using map()

celsius=[0,20,37,100]
fahrenheit=list(map(lambda c:(c * 9/5)+32,celsius))
print("Fahrenheit: ",fahrenheit)

#..................................................................................

#5) Find the length of each word in a list using map(). 

words=["apple","banana","kiwi","cherry"]
lengths=list(map(len,words))
print("Lengths: ",lengths)

#..................................................................................

#6) Add corresponding elements of two lists using map().

list1=[1,2,3,4]
list2=[10,20,30,40]
add=list(map(lambda x,y : x+y,list1,list2))
print("Sum List: ",add)

#...................................................................................

#7) Convert a list of full names to uppercase using map().

# names = ["John Doe","Alice Smith","Bob Marley"]
# uppercase=list(map(str.upper,names))
# print("Uppercase Names: ",uppercase)

#....................................................................................

#8) Reverse each string in a list using map().

words=["apple","banana","cherry"]
reversed=list(map(lambda w:w [::-1] ,words))
print("Reversed Words: ",reversed)

#.....................................................................................

#9) Multiply all numbers in a list by 10 using map().

numbers=[1,2,3,4,5]
multiplied=list(map(lambda x : x * 10,numbers))
print("Multiplied by 10: ", multiplied)

#......................................................................................

#10) Replace all spaces with dashes in a list of strings using map().

phrases=["hello world","python programming","map function"]
replaced=list(map(lambda s : s.replace(" ", "-"),phrases))
print("Replaced Phrases: ",replaced)

#.......................................................................................

#11) Convert a list of float numbers to integers using map().

# float= [1.2,2.5,3.9,4.0,5.7]
# int=list(map(int,float))
# print("Converted Integers: ",int)

#.........................................................................................

#12) Append the string "I" to each word in a list using map().

words=["like","love","enjoy"]
appended= list(map(lambda w: w + "I",words))
print("Appended Words: ",appended)

#.........................................................................................

#13) Convert a list of date strings ("2025-07-23") to datetime.date objects using map().

from datetime import datetime
date_strings=["2025-07-23","2025-08-01","2025-09-15"]
dates=list(map(lambda d: datetime.strptime(d, "%Y-%m-%d").date(), date_strings))
print("Datetime.date Objects: ",dates)


#...........................................................................................

#14) Count the number of vowels in each word in a list using map().

words=['cherry','banana','apple','berries']
vowels=list(map(lambda word : sum(1 for v in word.lower() if v in 'aeiou'),words))
print("Number of vowels in each word: ",vowels)

#............................................................................................

#15) Apply a list of functions to a single number using map().

def square(x):
    return x**2
def cube(x):
    return x**3
def double(x):
    return x*2
functions=[square,cube,double]
num=5
results=list(map(lambda f: f(num),functions))
print("Results: ",results)

#................................................................................................
