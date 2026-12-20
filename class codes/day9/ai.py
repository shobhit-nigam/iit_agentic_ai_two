import json
import os


def get_client():
    from dotenv import load_dotenv
    from openai import OpenAI

    load_dotenv()
    key = os.getenv("OPENAI_API_KEY", "")
    if not key or key == "replace_with_your_openai_api_key":
        raise RuntimeError("Set OPENAI_API_KEY in the .env file first.")
    return OpenAI(api_key=key, timeout=45.0, max_retries=0)


def respond(instructions, input_items, **options):
    with get_client() as client:
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-5.4-mini"),
            instructions=instructions,
            input=input_items,
            max_output_tokens=2500,
            **options,
        )
    if response.status != "completed":
        raise RuntimeError(f"OpenAI response did not complete: {response.status}")
    return response


def ask(role, task):
    response = respond(role, task)
    if not response.output_text:
        raise RuntimeError("Model returned no text; check for refusal or tool calls.")
    return response.output_text


def choose(role, task, choices):
    # Strict JSON Schema constrains the choice to one of the supplied IDs.
    response = respond(role, task, text={
        "format": {
            "type": "json_schema",
            "name": "choice",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {"choice": {"type": "string", "enum": list(choices)}},
                "required": ["choice"],
                "additionalProperties": False,
            },
        }
    })
    if not response.output_text:
        raise RuntimeError("No choice was returned.")
    choice = json.loads(response.output_text)["choice"]
    if choice not in choices:
        raise ValueError("Unexpected choice.")
    return choice


def pretty(value):
    return json.dumps(value, indent=2, ensure_ascii=False)
