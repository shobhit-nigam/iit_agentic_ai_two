from openai import OpenAI
from dotenv import load_dotenv
import time

load_dotenv()
client = OpenAI()
prompt = 'Explain how a car engine works. Explain the four stages with an example.'

for limit in [20, 50, 100, 500]:
    start = time.perf_counter()
    response = client.responses.create(model='gpt-4.1-mini', input=prompt, max_output_tokens=limit, temperature=0)
    elapsed = time.perf_counter() - start
    print('\n' + '=' * 60)
    print('Maximum output tokens:', limit)
    print(response.output_text)
    print('Input tokens:', response.usage.input_tokens)
    print('Output tokens:', response.usage.output_tokens)
    print('Total tokens:', response.usage.total_tokens)
    print('Status:', response.status)
    print('Incomplete details:', response.incomplete_details)
    print('Time:', round(elapsed, 2), 'seconds')
