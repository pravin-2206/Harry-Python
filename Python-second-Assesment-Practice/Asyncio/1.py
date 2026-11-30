import asyncio

async def square(n):
        await asyncio.sleep(1)
        return n*n

async def main():
        result=await asyncio.gather(square(3),square(4))
        print(result)
        
asyncio.run(main())