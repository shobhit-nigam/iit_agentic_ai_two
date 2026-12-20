from dotenv import load_dotenv
import os
from openai import OpenAI
load_dotenv()
client = OpenAI()
model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
# TODO: call client.responses.create and print text and usage.
