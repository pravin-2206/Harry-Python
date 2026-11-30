import asyncio

async def square(n):
        await asyncio.sleep(1)
        return n*n

async def main():
        result=await asyncio.gather(square(3),square(4))
        print(result)
        
asyncio.run(main())

print("threading example")

import threading
import time 

def square(n):
        print("square:",n*n)
        time.sleep(2)
        
def cube(n):
        print("cube:",(n*n*n))
        time.sleep(5)
        
t1=threading.Thread(target=square,args=[5])
t2=threading.Thread(target=cube,args=[2])

t1.start()
t2.start()

t1.join()
t2.join()

print("complated thread")

