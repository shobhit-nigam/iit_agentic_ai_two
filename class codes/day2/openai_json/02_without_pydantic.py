from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel, Field
import json

load_dotenv() 

client = OpenAI() 

class Person(BaseModel) :
    name : str 
    age : int = Field(ge=50) 

response = client.chat.completions.parse(
    model = "gpt-4o-mini", 
    messages = [
        {
            "role" : "user", 
            "content" : "Give me a person's name and age"
        }
    ],
    response_format = Person
)

answer = response.choices[0].message.parsed 

print("LLM + pydantic answer:\n", answer)  

print("-----------------")

print("\nFull API Response:")
print(json.dumps(answer.model_dump(), indent=2)) 

print("-----------------")

print("\nFull API Response:")
print(json.dumps(response.model_dump(), indent=2)) 

