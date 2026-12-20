from pathlib import Path
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parents[1] / ".env")
client = OpenAI()
model = os.environ["OPENAI_MODEL"]

# TODO: Accept feedback using input(). Ask the model to summarize it in two bullet points. Try: The chair is comfortable and easy to assemble, but delivery was late and the packaging was damaged.
# TODO: Send the prompt and print the response.
