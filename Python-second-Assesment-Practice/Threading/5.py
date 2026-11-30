# function call using arguments square and cube 

# Multithreading is a process of executing multiple threads concurrently within a single program
import threading
import time 

def square(num):
        print("Square of number:",num*num)
        time.sleep(1)
        
def cube(num):
        print("cube of number:",num*num*num)
        time.sleep(1)
        

t1=threading.Thread(target=square,args=[2])
t2=threading.Thread(target=cube,args=[2])

t1.start()
t2.start()

# t1.join()
# t2.join()

print("complete process of cube and square number")
        