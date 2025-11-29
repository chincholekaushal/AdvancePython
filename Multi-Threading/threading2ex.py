#.................................................................................................................

# Sleep Method

#.................................................................................................................

from threading import Thread

import time

def print_numbers():
    for i in range(5):
        time.sleep(1)
        print(f"{i}")     #01234

def print_alphabets():
    for letter in 'abcde':
        time.sleep(5)
        print(f"{letter}")  #abcde


t1=Thread(target=print_numbers)
t1.start()

t2=Thread(target=print_alphabets)
t2.start()

#...................................................................................................................