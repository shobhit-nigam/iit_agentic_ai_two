from pathlib import Path
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parents[1] / ".env")
client = OpenAI()
model = os.environ["OPENAI_MODEL"]

# TODO: Accept a customer complaint using input(). Build a prompt asking for a polite reply in three sentences or fewer. Try: My desk arrived with a damaged leg.
# TODO: Send the prompt and print the response.
