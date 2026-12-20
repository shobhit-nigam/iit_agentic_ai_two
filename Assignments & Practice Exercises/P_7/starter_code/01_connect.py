from pathlib import Path
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parents[1] / ".env")
client = OpenAI()
model = os.environ["OPENAI_MODEL"]

# TODO: Send the prompt: Introduce yourself as a customer support assistant in one sentence. Display the response.
# TODO: Send the prompt and print the response.
