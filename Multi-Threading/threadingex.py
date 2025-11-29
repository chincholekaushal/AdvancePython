#...................................................................................

# 1st Way Threading

#...................................................................................

from threading import Thread

class Job:
    def run(self):
        print("All is well...")


obj=Job()
t=Thread(target=obj.run)  #kaushal
t.start()

#t.start()  #run time error

t1=Thread(target=obj.run)  #yash
t1.start()


#.....................................................................................