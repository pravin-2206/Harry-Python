# import threading

from threading import Thread
from time import sleep
import time

def even():
        for i in range(10):
                if i%2==0:
                        print("even",i)
                        sleep(1)
                        
def odd():
        for i in range(5):
                if i%2!=0:
                        print(i)
                        sleep(2)
                        

t1=Thread(target=even)

t2=Thread(target=odd)

t1.start()
t2.start()

t1.join()
t2.join()

print("End Task")