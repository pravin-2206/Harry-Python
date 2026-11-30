import asyncio

async def cube(n):
        await asyncio.sleep(2)
        return n*n*n

async def main():
        result=await asyncio.gather(cube(2),cube(4),cube(5))
        print(result)
        
asyncio.run(main())