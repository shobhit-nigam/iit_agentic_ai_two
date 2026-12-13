import os 
import json 
from dotenv import load_dotenv 
#from openai import OpenAI 

import openai

# load environment variables from .env 
load_dotenv() 

#intialize OpenAI client 
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))  

def ask_openai(question):

    request_data = {
        "model" : "gpt-4.1-mini", 
        "question" : question
    }

    response = client.responses.create (
        model = request_data["model"], 
        input = request_data["question"]
    )

    result = {
        "question":question, 
        "answer" : response.output_text
    }

    return result 

user_question = input("please ask your question:\n")  

result = ask_openai(user_question) 

print(json.dumps(result, indent=4)) 



