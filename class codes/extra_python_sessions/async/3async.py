import asyncio 
import time

async def prepare_order (customer) : 
    print(f"Preparing order for {customer}")
    await asyncio.sleep(2)
    print(f"order ready for {customer}") 


async def main(): 
    await asyncio.gather(
        prepare_order("Tashfin"), 
        prepare_order("Nikunj"), 
        prepare_order("Saroj")
    )

start = time.perf_counter() 

asyncio.run(main())

end = time.perf_counter() 

print(f"Total time : {end - start:.2f} seconds") 