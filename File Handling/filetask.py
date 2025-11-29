#........................................................................................................................

#1) Write a python program that writes a list of string to a file each string on a new line using functional programming

def list_of_string(filename,list1):
    f=open(filename,"w")
    for i in list1:
        f.write(i+"\n")

list_of_string("fruits.txt",["apple","banana","mango","grapes"])

#........................................................................................................................

#2) Appending a file
# Write a python program to append a string to an existing file 

def append_file(filename,string1):
    f=open(filename,"a")
    f.write("\n"+string1)

append_file("colors.txt","pink")

#..........................................................................................................................

#3) Copying a file 
# Write a python program to copy the content of one file to another file

def copy(source,destination):
    f=open(source,"r")
    content=f.read()

    f1=open(destination,"w")
    f1.write(content)

copy("file1.txt","file2.txt")   

#............................................................................................................................

#4) Counting specfic wword in a file
# Write a python program to read a text file and count the occurence of a specific word

def count_word(filename,word):
    f=open(filename,"r")
    data=f.read()
    w=data.split()
    print(w)
    print(w.count(word))

count_word("colors.txt","pink")

#............................................................................................................................
