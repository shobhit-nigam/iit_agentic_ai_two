from openai import OpenAI

client = OpenAI(
    timeout=10.0 , 
    max_retries=3
) 