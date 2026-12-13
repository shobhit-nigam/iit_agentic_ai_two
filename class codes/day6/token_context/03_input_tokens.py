from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()
prompts = [
    'Can I return my laptop?',
    'I purchased a laptop 20 days ago. Can I return my laptop?',
    '''Company return policy:
Laptops can be returned within 30 days.
The original invoice is required.
Opened laptops have a 10% restocking fee.

Customer details:
Purchased 20 days ago.
Original invoice available.
Laptop has been opened.

Can I return my laptop?
Answer using the company policy.''', 

'''The laptop has a silver body.
It has a 15-inch display.
It has a backlit keyboard.
It has 16 GB RAM.
It has a powerful processor.
It supports Wi-Fi and Bluetooth.
It weighs approximately 2 kilograms.

Can I return my laptop?'''
]
for i, prompt in enumerate(prompts, start=1):
    response = client.responses.create(model='gpt-4.1-mini', input=prompt, max_output_tokens=200, temperature=0)
    print('\nEXPERIMENT:', i)
    print('-' * 50)
    print(response.output_text)
    print('Input tokens:', response.usage.input_tokens)
    print('Output tokens:', response.usage.output_tokens)
    print('Total tokens:', response.usage.total_tokens)
