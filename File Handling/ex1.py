#...........................................................................................

#1) To count no of characters


f=open("hello.txt","r")
data=f.read()
count=0
for i in data:
    if i.isalnum():
        count=count+1
print("No of character=",count)


#...........................................................................................

#2) To count no of digits

f=open('hello.txt','r')
data=f.read()
count=0
for i in data:
    if i.isdigit():
        count +=1
print("No. of digits =", count)


#............................................................................................

#3) To count no of lines

count=0
with open("hello.txt","r") as f:
    for line in f:
        count += 1

print("Number of lines =", count)


#.............................................................................................

#4) To count no of words

with open("hello.txt", "r") as f:
    text=f.read()
words=text.split()
print(words)
print("Number of words:", len(words))

#............................................................................................

