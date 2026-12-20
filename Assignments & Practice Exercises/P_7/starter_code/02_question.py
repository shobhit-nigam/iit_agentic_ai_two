from pathlib import Path
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parents[1] / ".env")
client = OpenAI()
model = os.environ["OPENAI_MODEL"]

# TODO: Use input() to accept a question, send it to the model and print the answer. Try: How do I clean my office chair?
# TODO: Send the prompt and print the response.
