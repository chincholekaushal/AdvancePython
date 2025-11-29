#.........................................................................................................................

#1) Exercise 1: Create a dictionary with numbers and their squares.
#   Create a dictionary where the keys are integers from 1 to 10, and the values are the square of those integers.


l=[1,2,3,4,5,6,7,8,9,10]
squares={num: num**2 for num in range(1,11)}
print(squares)

#...........................................................................................................................

#2) Exercise 2: Filter even numbers Given a list of integers, create a dictionary where the keys are the even numbers from the list, 
# and the values are those numbers multiplied by 2.5)

l=[1,2,3,4,5,6,7,8,9,10]
mul={num:num**2 for num in l if num%2==0}
print(mul)

#...........................................................................................................................

#3) Exercise 3: Create a dictionary with word lengths Given a list of words, create a dictionary where the keys are the words, 
# and the values are the lengths of those words.

words=["apple","banana","cherry","date"] 
length={word: len(word) for word in words}
print(length)

#...............................................................................................................................

#4) Exercise 4:Swap keys and values
#Given a dictionary where the keys are names of people and the values are their ages, 
# create a new dictionary where the ages are the keys and the names are the values.

people={"john":45,"blake":60,"martin":37,"tiger":30,"joe":56}
swapped={name : age for name,age in people.items()}
print(swapped)


swapped={age : name for name,age in people.items()}
print(swapped)

#.................................................................................................................................

#5) Exercise 5: Remove items with a value less than 50
#Given a dictionary with student hames as keys and their scores as values, 
# create a new dictionary that only contains students with scores greater than or equal to 50.

student={"john":45,"blake":60,"martin":37,"tiger":30,"joe":56}
passed={name : score for name,score in student.items() if score>=50}
print(passed)


#.................................................................................................................................

#6) Exercise 6: Create a dictionary with frequency count
#Given a list of integers, create a dictionary that counts the frequency of each number in the list.

numbers=[2,4,2,8,6,4,2,8,8,6]
frequency={num : numbers.count(num) for num in set(numbers)}
print(frequency)

#..................................................................................................................................

#7) Exercise 7: Create a dictionary from two lists
#Given two lists: one with student names and the other with their corresponding scores, 
#create a dictionary where the student names are the keys and the scores are the values.


names=["Alice","Bob","Charlie","David"]
scores=[85,92,78,90]
scores={names[i] : scores[i] for i in range(len(names))}
print(scores)

# scores={name : score for name,score in zip(names,scores)}
# print(scores)

#...................................................................................................................................

#8) Exercise 8: Generate a nested dictionary with grades
#Given a list of students and their corresponding marks, create a nested dictionary where each student is a key, 
#and their value is a dictionary containing their marks and a "pass/fail" status.
#The "pass" status should be given to students who scored above 40.

names=["Alice","Bob","Charlie","David"]
scores=[85,92,78,90]
status=['pass' if marks>=40 else 'fail' for marks in student.values()]
print(status)

#.....................................................................................................................................

#9) Exercise 9: Filter out vowels from a string
#Given a string, create a dictionary where the keys are the character's from the string (excluding wewels),
# and the values are the number of times each character appears in the string,

text="programming in python"
result={ch: text.count(ch) for ch in text if ch.lower() not in "aeiou " }
print(result)


#......................................................................................................................................

#10) Exercise 10: Create a dictionary with cubes of odd numbers
#Given a range of numbers from 1 to 20, create a dictionary where the keys are the odd numbers,
#  and the values are the cubes of those odd numbers.

result={x : x**3 for x in range(1,21) if x%2!=0}
print(result)

#........................................................................................................................................