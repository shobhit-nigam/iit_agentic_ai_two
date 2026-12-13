import os,asyncio
from dotenv import load_dotenv
from openai import AsyncOpenAI
load_dotenv();client=AsyncOpenAI()
async def stream_response():
    async with client.responses.stream(model=os.environ['OPENAI_MODEL'],input='Explain how DNS resolution works in five steps.') as stream:
        async for event in stream:
            if event.type=='response.output_text.delta': print(event.delta,end='',flush=True)
    print()
asyncio.run(stream_response())
