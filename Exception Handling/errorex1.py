#....................................................................................................

# Without using Exception Handling

# a=10
# b=0
# c=a/b
# print(c) #ZeroDivisionError: division by zero

#.....................................................................................................

# Using Exception Handling

a=10
b=0
try:
    c=a/b
except:
    print("Number is not divisble by 0")  

#........................................................................................................

l=[10,20,30]
try:
    print(l[5])

except ZeroDivisionError:
    print("number is not divisible by zero")

except IndexError:
     print("index out of range")

except:
    print("Exception occure")


#...........................................................................................................