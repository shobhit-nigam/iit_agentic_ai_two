import time 
import asyncio
def greet():
    print("hello")
    time.sleep(2)
    print("welcome")

greet() 

print("-----------------------")

async def new_greet():
    print("hello")
    await asyncio.sleep(2)
    print("welcome")

asyncio.run(new_greet())    




