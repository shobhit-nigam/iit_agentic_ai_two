import os,time,csv,statistics
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
prompt='Give three concise troubleshooting steps for a failed corporate VPN connection.'
rows=[]
for provider in ['openai','anthropic']:
    prefix=provider.upper()
    if not os.getenv(prefix+'_API_KEY') or not os.getenv(prefix+'_MODEL'): continue
    model=os.environ[prefix+'_MODEL']
    if provider=='openai': client=OpenAI()
    else:
        from anthropic import Anthropic
        client=Anthropic()
    for i in range(5):
        start=time.perf_counter(); first=None
        if provider=='openai':
            with client.responses.stream(model=model,input=prompt,max_output_tokens=300) as stream:
                for e in stream:
                    if e.type=='response.output_text.delta' and e.delta and first is None: first=time.perf_counter()
                r=stream.get_final_response()
            a,b=r.usage.input_tokens,r.usage.output_tokens
        else:
            with client.messages.stream(model=model,max_tokens=300,messages=[{'role':'user','content':prompt}]) as stream:
                for delta in stream.text_stream:
                    if delta and first is None: first=time.perf_counter()
                r=stream.get_final_message()
            a,b=r.usage.input_tokens,r.usage.output_tokens
        elapsed=time.perf_counter()-start
        pi,po=os.getenv(prefix+'_INPUT_PRICE'),os.getenv(prefix+'_OUTPUT_PRICE')
        cost=(a*float(pi)+b*float(po))/1e6 if pi and po else None
        rows.append(dict(provider=provider,model=model,trial=i+1,ttft=first-start if first else None,latency=elapsed,input_tokens=a,output_tokens=b,cost=cost))
        print(rows[-1])
if rows:
    with open('benchmark.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    for p in set(r['provider'] for r in rows):
        print(p,'median latency',statistics.median(r['latency'] for r in rows if r['provider']==p))
