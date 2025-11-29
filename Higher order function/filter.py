#........................................................................

#reduce()---
#syntax:-
#filter(function,iterable)

#........................................................................

#1) To find out even number

l=[1,2,3,4,5]
even=list(filter(lambda n: n%2==0,l))
print(even)

#.........................................................................

#2) To find out odd no 

l=[1,2,3,4,5]
odd=list(filter(lambda n: n%2!=0,l))
print(odd)

#..........................................................................

#3) To find out positive nos

num=[34,-67,56,12,-38]
positive=list(filter(lambda n: n>0,num))
print(positive)

#............................................................................

#4) To display person who is eleigible for voting or not ---age>18

person={'john':34,'martin':12,'tiger':56,'scoot':15}
eligible=dict(filter(lambda t: t[1]>=18,person.items()))
print(eligible)

#...............................................................................

#5) To display student whose marks is less than 40...fail

students={'pooja':66,'anjua':34,'prachi':36,'nisha':55,'rani':46}
status=dict(filter(lambda m : m[1]<40,students.items()))
print(status)


#.................................................................................

#6) To filter out name which is presnt 'i' charchter

names={'pooja':66,'anjua':34,'prachi':36,'nisha':55,'rani':46}
ichar=dict(filter(lambda ch :'i' in ch[0],names.items() ))
print(ichar)

#..................................................................................

#7) To filter out name whose start from 'a' charchter

names={'pooja':66,'anjua':34,'prachi':36,'nisha':55,'rani':46}
achar=dict(filter(lambda ch : ch[0].startswith('a'),names.items() ))
print(achar)

#....................................................................................

#8) To filter out name whose start from vowels

names={'pooja':66,'anuja':34,'prachi':36,'nisha':55,'isha':46,'amruta':45}
vow=dict(filter(lambda ch :ch[0][0] in 'aeiou',names.items()))
print(vow)

#......................................................................................

#9) To display palindrome string

emp=['yash','nitin','bob','anuj','nayan']
palin=list(filter(lambda v:v==v[::-1],emp))
print(palin)

#........................................................................................

#10) To display products whose price is greater than 20000 and less than 50000

product={'laptop':45000,'mouse':2000,'mobile':25000,'shirt':1000}
prod=dict(filter(lambda c : c[1] > 20000 and c[1] < 50000 , product.items()))
print(prod)

#.........................................................................................


