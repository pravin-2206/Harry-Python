import threading
import time

def fun(seconds):
        print("display sleeping time{seconds} second")
        
        time.sleep(seconds)
time1=time.perf_counter()        
# fun(2) # normal code 
# fun(3)
# fun(4)

# time2=time.perf_counter()
# print(time2-time1)

# same code using threads
t1=threading.Thread(target=fun,args=[2])
t2=threading.Thread(target=fun,args=[3])
t3=threading.Thread(target=fun,args=[1])

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()


time2=time.perf_counter()
print(time2-time1)