from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv() 

client = OpenAI() 

response = client.chat.completions.create(
    model = "gpt-4o-mini", 
    messages = [
        {
            "role" : "user", 
            "content" : "Give me a person's name and age as JSON only"
        }
    ]
)

answer = response.choices[0].message.content 

print("LLM answer:\n", answer)  

print("-----------------")

print("\nFull API Response:")
print(json.dumps(response.model_dump(), indent=2)) 