#.....................................................................................................

class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

s1=student("kunal",34)
print(s1.name)
s1.name="rajesh"   #modify
print(s1.name)        

#......................................................................................................

import collections
student=collections.namedtuple('student',['name','age'])
s1=student('rahul',23)
s2=student('rajesh',25)
print(s1.name)
print(s2.age)

#s1.age=27   #attributeError : can't set attribute

#.......................................................................................................