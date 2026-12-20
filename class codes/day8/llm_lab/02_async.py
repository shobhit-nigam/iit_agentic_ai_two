import os,time,asyncio
from dotenv import load_dotenv
from openai import AsyncOpenAI
load_dotenv();
client=AsyncOpenAI();
model=os.environ['OPENAI_MODEL']
tickets=['VPN connection fails after password reset.','Outlook repeatedly requests authentication.','Application cannot connect to the database.']
# semaphore = asyncio.Semaphore(5) 

async def resolve_ticket(ticket):
    start=time.perf_counter();
    response=await client.responses.create(model=model,input=f'Suggest three troubleshooting steps: {ticket}')
    print(f'{ticket}: {time.perf_counter()-start:.2f}s');
    return response.output_text

async def main():
    print('SEQUENTIAL EXECUTION');
    start=time.perf_counter()
    for ticket in tickets: await resolve_ticket(ticket)
    print(f'Total: {time.perf_counter()-start:.2f}s');
    print('CONCURRENT EXECUTION');start=time.perf_counter()
    results=await asyncio.gather(*[resolve_ticket(ticket) for ticket in tickets]);
    print(f'Total: {time.perf_counter()-start:.2f}s');
    print(results[0])
asyncio.run(main())
