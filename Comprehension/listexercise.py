#..................................................................................................................

# Exercises:-

#..................................................................................................................

#1) a variable named uppercased fruits to hold the outputs of the list comprehension.

fruits=['apple','banana','kiwi','cherry','mango']
upper=[i.upper() for i in fruits]
print(upper)

#..................................................................................................................

#2) Create a variable named capitalized_fruits and use a list comprehension to produce this output.

fruits=['apple','banana','kiwi','cherry','mango']
cap=[i.capitalize() for i in fruits] 
print(cap)

#...................................................................................................................

#3) Use a list comprehension to make a variable named fruits with more than two vowels.

fruits=['apple','banana','kiwi','cherry','mango']
more_than_two_vowels=[i for i in fruits if len([j for j in i if j in 'aeiou'])>2]
print(more_than_two_vowels)

#..................................................................................................................

#4) Make a variable nameed fruits with only two vowels.

fruits=['apple','banana','kiwi','cherry','mango']
only_two_vowels=[i for i in fruits if len([j for j in i if j.lower() in 'aeiou'])==2]
print(only_two_vowels)

#..................................................................................................................

#5) Make a list that contains each fruit with more than 5 characters.

fruits=['apple','banana','kiwi','cherry','mango']
more_5=[i for i in fruits if len(i)>5]     
print(more_5)

#..................................................................................................................

#6) Make a list that contains each fruit with exactly 5 characters.

fruits=['apple','banana','kiwi','cherry','mango']
exactly_5=[i for i in fruits if len(i)==5]  
print(exactly_5)

#..................................................................................................................

#7) Make a list that contains fruits that have less than 5 characters.

fruits=['apple','banana','kiwi','cherry','mango']
less_5=[i for i in fruits if len(i)<5]  
print(less_5)

#..................................................................................................................

#8) Make a list containing the number of characters in each fruit.

fruits=['apple','banana','kiwi','cherry','mango']
num_char=[len(i) for i in fruits]       
print(num_char)

#..................................................................................................................

#9) Make a variable named fruits_with_letter_a that contains a list of only the fruits that contain the letter "a".

fruits=['apple','banana','kiwi','cherry','mango']   
fruits_a=[i for i in fruits if 'a' in i]
print(fruits_a)

#`..................................................................................................................

#10) Make a variable named even_numbers that holds only the even numbers.

l=[1,2,3,4,5,6,7,8,9,10]
evev=[i for i in l if i%2==0]  
print(evev)

#..................................................................................................................

#11) Make a variable named odd_numbers that holds only the odd numbers.

l=[1,2,3,4,5,6,7,8,9,10]
odd=[i for i in l if i%2!=0]
print(odd)

#..................................................................................................................

#12) Make a variable named positive_numbers that holds only the positive numbers.

l=[14,-54,76,83,-45,-23,89]
pos=[i for i in l if i>0]   
print(pos)

#..................................................................................................................

#13) Make a variable named negative_numbers that holds only the negative numbers.

l=[14,-54,76,83,-45,-23,89]
neg=[i for i in l if i<0]   
print(neg)

#..................................................................................................................

#14) Use a list comprehension w/a conditional in order to produce a list of numbers with 2 or more numerals.

str=['kaushal123','aryan45','subhod625','kaif70']
num_2_or_more=[i for i in str if len([j for j in i if j.isdigit()])>2]
print(num_2_or_more)

#..................................................................................................................

#15) Make a variable named numbers_squared that contains the numbers list with each element squared.

num=[1,2,3,4,5,6,7,8,9,10]
square=[i**2 for i in num]   
print(square)

#..................................................................................................................

#16) Make a variable named odd_negative_numbers that contains only the numbers that are both odd and negative.

num=[14,-54,76,83,-45,-23,89]
odd_neg=[i for i in num if i<0 and i%2!=0]
print(odd_neg)

#..................................................................................................................

#17) Make a variable named numbers_plus_5 that contains a list of each number plus five.

num=[14,-54,76,83,-45,-23,89]
plus_5=[i+5 for i in num]   
print(plus_5)

#..................................................................................................................

