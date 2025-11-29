#...............................................................................................................

# Dictionary Comprehension

#...............................................................................................................

# Syntax:- 
#     var_name={key : value for variable in sequence}

#..............................................................................................................

#1) To print square of 1 to 5 numbers

# l=[1,2,3,4,5]
# d={}
# for i in l:
#     d[i]=i**2
# print(d) 
  

# Using Dictionary Comprehension

# l=[1,2,3,4,5]
# square={i : i**2 for i in l}
# print(square)

#..................................................................................................................

#2) To increase student marks by 5

student={"john":45,"blake":60,"martin":67,"tiger":80}
inc={name : marks+5 for name,marks in student.items() }
print(inc)

#..................................................................................................................

#3) To display student whose marks is greater than 50

grt={name : marks for name,marks in student.items() if marks>=50 }
print(grt)

#....................................................................................................................

#4) To display person who is eligible for voting

person={"pooja":14,"anjua":56,"nisha":12,"rani":34}
eligible={name : age for name,age in person.items() if age>=18}
print(eligible)

#.....................................................................................................................

#5) To display product having price 10000 to 20000.

product={"laptop":55000,"shirts":800,"Tv":18000,"Mobiles":19000}
store={name : price for name,price in product.items() if price>=10000 and price<=20000}
print(store)

#.....................................................................................................................

# If-else

#6) To display student status pass or fail

student={"john":45,"blake":60,"martin":37,"tiger":30,"joe":56}
status=['pass' if marks>=40 else 'fail' for marks in student.values()]
print(status)

#........................................................................................................................

#7) To display person who is eligible for voting or not.

person={"pooja":14,"anjua":56,"nisha":12,"rani":34}
voting=['eligible' if age>=18 else 'not eligible' for age in person.values()]
print(voting)

#..........................................................................................................................
       

