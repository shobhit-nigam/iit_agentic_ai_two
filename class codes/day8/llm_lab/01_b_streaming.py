import os,time
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv();
client=OpenAI();
model=os.environ['OPENAI_MODEL']
prompt='An employee can connect to Wi-Fi but cannot access the corporate VPN. Explain eight troubleshooting steps.'

#Non-streaming request
start=time.perf_counter();              #high resolution elapsed time 
response=client.responses.create(model=model,input=prompt) 


print('\n--- NON-STREAMING ---\n',response.output_text);
print(f'Total latency: {time.perf_counter()-start:.2f}s')
# adding token usage for non-streaming 
print(f"Total Tokens    :{response.usage.total_tokens}")

print('\n--- STREAMING ---\n');
start=time.perf_counter();
first_text_time=None
with client.responses.stream(model=model,input=prompt) as stream:
    for event in stream:
        if event.type=='response.output_text.delta':
            if event.delta and first_text_time is None: 
                first_text_time=time.perf_counter()
            print(event.delta,end='',flush=True)
    final_response=stream.get_final_response()
end=time.perf_counter()
if first_text_time is not None: 
    print(f'\nTTFT: {first_text_time-start:.2f}s')
print(f'Total latency: {end-start:.2f}s');
print(f'Token usage: {final_response.usage}')
print(f"Total Tokens    :{response.usage.total_tokens}")
