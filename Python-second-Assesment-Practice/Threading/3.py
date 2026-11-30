from threading import Thread
from time import sleep

def task():
        for i in range(5):
                print(i)
                sleep(1) # pause one seconds
                
t=Thread(target=task) # create thread

t.start() # start thread

t.join() # wait for complete thread 

print("end program")