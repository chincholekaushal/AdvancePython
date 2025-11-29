#........................................................................................

#1) if there is expception in try block then expect block will be run

#2)  if there is no expception in try block then else block will be run

#3) only one block will be run (either except or else)

#4) finally block will be run in both cases

#.........................................................................................

a=12
b=0
try:
    c=a/b
except Exception as e:
     print(f"Msg  : {e}")
else:
    print(c)

finally:
    print("It is a finally block") 

#.........................................................................................
     