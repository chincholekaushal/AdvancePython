#.....................................................................................................................

#1) Append data to an existing file: Write a program that appends new data to an existing file.

def append_to_file(filename, data):
    with open(filename,'a') as file:
        file.write(data + '\n') 

append_to_file('example.txt','New line of data')

#.....................................................................................................................

#2) Copy a file: Create a program that copies the contents of one file to another.

def copy_file(source,destination):
    with open(source,'r') as src:
        content=src.read()
    with open(destination,'w') as dest:
        dest.write(content)
copy_file('example.txt','copy_of_example.txt')

#......................................................................................................................

#3) Merge two files: Write a program that merges the contents of two files into a single file.

def merge_files(file1,file2,output_file):
    with open(file1,'r') as f1, open(file2, 'r') as f2, open(output_file, 'w') as out:
        out.write(f1.read() + '\n' + f2.read())
merge_files('example.txt','copy_of_example.txt','merged_file.txt')

#......................................................................................................................

#4) Count the number of lines in a file: Create a program that counts the number of lines in a file.

def count_lines(filename):
    with open(filename,'r') as file:
        lines=file.readlines()
        print(f'The file {filename} has {len(lines)} lines.')   
count_lines('example.txt')

#......................................................................................................................

#5) Count the number of words in a file: Write a program that counts the number of words in a file.

def count_words(filename):
    with open(filename,'r') as file:
        content=file.read()
        words=content.split()
        print(f'The file {filename} has {len(words)} words.')
count_words('example.txt')

#......................................................................................................................

#6) Find a specific word in a file: Create a program that searches for a specific word in a file and returns its frequency.

def find_word(filename, word):
    with open(filename,'r') as file:
        content=file.read()
        words=content.split()
        frequency=words.count(word)
        print(f'The word "{word}" appears {frequency} times in the file {filename}.')
find_word('example.txt','data')

#......................................................................................................................

#7) Replace a word in a file: Write a program that replaces a specific word with another word in a file.

def replace_word(filename, old_word, new_word):
    with open(filename,'r') as file:
        content=file.read()
    content=content.replace(old_word, new_word)
    with open(filename,'w') as file:
        file.write(content)
replace_word('example.txt','data','information')

#......................................................................................................................

#8) Delete a line from a file: Create a program that deletes a specific line from a file.

def delete_line(filename, line_number):
    with open(filename,'r') as file:
        lines=file.readlines()
    if 0 < line_number <= len(lines):
        del lines[line_number - 1]
        with open(filename,'w') as file:
            file.writelines(lines)
    else:
        print("Line number out of range.")
delete_line('example.txt', 2)

#......................................................................................................................

#9) Read a specific line from a file:
#   Write a program that reads and prints a specific line number from a file.

def read_specific_line(filename, line_number):
    with open(filename,'r') as file:
        lines=file.readlines()
    if 0 < line_number <= len(lines):
        print(f'Line {line_number}: {lines[line_number - 1].strip()}')
    else:
        print("Line number out of range.")
read_specific_line('example.txt', 1)

#......................................................................................................................

#10) Reverse the contents of a file:
#    Create a program that reads a file and writes its contents in reverse order (line by line or word by word) into a new file.

def reverse_file_contents(source, destination):
    with open(source,'r') as src:
        lines=src.readlines()
    with open(destination,'w') as dest:
        for line in reversed(lines):
            dest.write(line)
reverse_file_contents('example.txt','reversed_example.txt')

#.......................................................................................................................

#11) Sort lines in a file:
#    Write a program that reads lines from a file and writes them into another file in sorted order.

def sort_file_lines(source, destination):
    with open(source,'r') as src:
        lines=src.readlines()
    lines.sort()
    with open(destination,'w') as dest:
        dest.writelines(lines)
sort_file_lines('example.txt','sorted_example.txt')

#.......................................................................................................................

#12) Remove blank lines from a file:
#    Create a program that removes all empty lines from a file.

def remove_blank_lines(source, destination):
    with open(source,'r') as src:
        lines=src.readlines()
    with open(destination,'w') as dest:
        for line in lines:
            if line.strip():
                dest.write(line)
remove_blank_lines('example.txt','no_blank_lines.txt')

#.......................................................................................................................

#13) Find and print the longest line in a file:
#    Write a program that finds the longest line (by character count) in a file and prints it.

def find_longest_line(filename):
    with open(filename,'r') as file:
        lines=file.readlines()
    longest_line=max(lines, key=len)
    print(f'The longest line is: {longest_line.strip()}')
find_longest_line('example.txt')

#.......................................................................................................................

#14) Count character frequency in a file:
#    Create a program that counts how many times each character (a-z) appears in a file.

def count_character_frequency(filename):
    with open(filename,'r') as file:
        content=file.read().lower()
    frequency={}
    for char in content:
        if char.isalpha():
            frequency[char]=frequency.get(char, 0) + 1
    for char, count in sorted(frequency.items()):
        print(f'{char}: {count}')
count_character_frequency('example.txt')

#.......................................................................................................................

#15) Convert file content to uppercase/lowercase:
#    Write a program that reads the contents of a file and writes them to another file in all uppercase or lowercase letters.

def convert_case(source, destination, to_upper=True):   
    with open(source,'r') as src:
        content=src.read()
    if to_upper:
        content=content.upper()
    else:
        content=content.lower()
    with open(destination,'w') as dest:
        dest.write(content)
convert_case('example.txt','uppercase_example.txt', to_upper=True)

#.......................................................................................................................

#16) Split a file into multiple files:
#    Create a program that splits a large file into smaller files (e.g., every N lines).

def split_file(source, lines_per_file):
    with open(source,'r') as src:
        lines=src.readlines()
    for i in range(0, len(lines), lines_per_file):
        with open(f'part_{i//lines_per_file + 1}.txt','w') as part_file:
            part_file.writelines(lines[i:i + lines_per_file])
split_file('example.txt', 2)

#.......................................................................................................................

#17) Count the number of characters in a file:
#    Write a program that counts the total number of characters in a file.

def count_characters(filename):
    with open(filename,'r') as file:
        content=file.read()
        print(f'The file {filename} has {len(content)} characters.')
count_characters('example.txt')

#.......................................................................................................................

#18) Display the last N lines of a file (like tail):
#    Write a program that reads and displays the last N lines from a file.

def display_last_n_lines(filename, n):
    with open(filename,'r') as file:
        lines=file.readlines()
        for line in lines[-n:]:
            print(line.strip())
display_last_n_lines('example.txt', 2)

#.......................................................................................................................

#19) Check if a file exists and is readable:
#    Write a program that checks whether a file exists and whether the user has read permissions.

import os   
def check_file_readable(filename):
    if os.path.isfile(filename) and os.access(filename, os.R_OK):
        print(f'The file {filename} exists and is readable.')
    else:
        print(f'The file {filename} does not exist or is not readable.')
check_file_readable('example.txt')

#.......................................................................................................................

#20) Backup a file before modification:
#    Before modifying a file (like replacing or deleting content), create a program that creates a backup copy of the original file.

import shutil
def backup_file(filename):
    backup_filename=filename + '.bak'
    shutil.copyfile(filename, backup_filename)
    print(f'Backup of {filename} created as {backup_filename}.')
backup_file('example.txt')

#........................................................................................................................