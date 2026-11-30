from threading import Thread
from time import sleep

def task():
        print("Thread is running")
        # sleep(2)
        
t=Thread(target=task) # create thread

t.start() # start thread 

t.join() # wait to complete thread

print("Main program end")