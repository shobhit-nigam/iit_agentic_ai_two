from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv() 

client = OpenAI() 

response = client.responses.create(
    model = "gpt-5-mini", 
    tools = [
        {
            "type" : "web_search"
        } 
    ],
    input = "What is Shubman Gill's latest Test batting average as of Today?  Include the source and date"
)

print(response.output_text) 