#........................................................................................................

# Thread Synchronization

#.......................................................................................................

import threading
lock=threading.Lock()

def print_numbers():
    for i in range(5):
        with lock:
            print(f"Numbers: {i}")

def print_letters():
    for letter in "ABCDE":
        with lock:
            print(f"Letters: {letter}")

# Creating Threads

thread1=threading.Thread(target=print_numbers)
thread2=threading.Thread(target=print_letters)

# Start The Threads

thread1.start()
thread2.start()

#........................................................................................................