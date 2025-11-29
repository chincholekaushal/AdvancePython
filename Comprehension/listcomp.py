#.................................................................................................................

# 1] List Comprehension

#    syntax:-
#     varname=[expression for var in sequence]

#..................................................................................................................

#1) To Display square of all elements of a list

l=[1,2,3,4,5]
sq=[]
for i in l:
    sq.append(i**2)
print(sq)    

# Using List Comprehension

l=[1,2,3,4,5]
square=[i**2 for i in l]
print(square)

#..................................................................................................................

#2) To Find out length of every string

names=['kaif','aryan','subhod','kaushal']
length_str=[len(i) for i in names]
print(length_str)

#..................................................................................................................

#3) To convert all string to upper case

names=['kaif','aryan','subhod','kaushal']
upper_str=[i.upper() for i in names]    
print(upper_str)

#..................................................................................................................

#4) To print reversed string

names=['kaif','aryan','subhod','kaushal']
rev_str=[i[::-1] for i in names]
print(rev_str)

rev=[''.join(reversed(i)) for i in names]
print(rev)

#..................................................................................................................

#5) To convert lower case

fruits=['MANGO','KIWI','CHERRY','BANANA']
lower_str=[i.lower() for i in fruits]        
print(lower_str)


#..................................................................................................................

#6) Covert the string Capitalize

fruits=['mango','kiwi','cherry','banana']
cap_str=[i.capitalize() for i in fruits] 
print(cap_str)

#..................................................................................................................

#  syntax:-
#    varname=[expression for var in sequence if condition]

#..................................................................................................................

#1) To print even numbers from a list

l=[1,2,3,4,5,6,7,8,9,10]
even=[num for num in l if num%2==0]
print(even)

#..................................................................................................................

#2) To display positive numbers from a list

numbers=[-10,20,-30,40,-50,60,-70,80,-90,100]
pos=[i for i in numbers if i>0]
print(pos)

#..................................................................................................................

#3) To display negative numbers from a list

numbers=[-10,20,-30,40,-50,60,-70,80,-90,100]
neg=[i for i in numbers if i<0]
print(neg)

#..................................................................................................................

#4)  To display string whose start with vowel

names=['kaif','aryan','subhod','kaushal','om','isha']
vowel=[i for i in names if i[0] in 'aeiou']
print(vowel)

#..................................................................................................................

#5) To display digits from a list

str="admin123"
digits=[i for i in str if i.isdigit()]
print(digits)

#..................................................................................................................

# if else in List Comprehension :-

#  syntax:-
#   varname=[expression1 if condition else expression2 for var in sequence]

#................................................................................................................

# Even---Square / Odd---Cube

num=[1,2,3,4,5]
square=[i**2 if i%2==0 else i**3 for i in num]
print(square)

#..................................................................................................................