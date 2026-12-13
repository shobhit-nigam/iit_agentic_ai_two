import os
from pathlib import Path
from time import perf_counter

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

MODEL = "gpt-4.1-mini"

FACT = "Active ticket QS-8421. Its approved exception code is VIOLET-73."
QUESTION = "What is the approved exception code for QS-8421? Reply with only the code."
RULE = (
    "Use only the records provided for the active ticket. "
    "If the requested code is missing, reply with exactly NEED_CONTEXT."
)
ARCHIVE = [
    f"Archived ticket {number:03d}. The carrier confirmed the delivery scan. "
    "The support team documented the handoff in the weekly review. "
    "This closed ticket is unrelated to the active ticket."
    for number in range(1, 101)
]
HISTORY = [FACT, *ARCHIVE]
BRIEF = (
    "Write a QuickShop training brief with eight numbered sections. "
    "Use two complete sentences per section. Cover order lookup, damaged items, "
    "refunds, delivery delays, privacy, escalations, follow-up, and quality review. "
    "End with a separate line that says END OF BRIEF."
)


def ask(client, instructions, records, question, output_cap):
    prompt = "\n".join([*records, "", question]).strip()
    started = perf_counter()
    response = client.responses.create(
        model=MODEL,
        instructions=instructions,
        input=prompt,
        max_output_tokens=output_cap,
        store=False,
    )
    elapsed = perf_counter() - started

    print(response.output_text.strip() or "(No visible text)")
    print(f"Status: {response.status}")
    if response.incomplete_details:
        print(f"Reason: {response.incomplete_details.reason}")

    usage = response.usage
    if usage is None:
        print("The API did not report token usage.")
        return

    cached = usage.input_tokens_details.cached_tokens if usage.input_tokens_details else 0
    uncached = usage.input_tokens - cached
    usd = (uncached * 0.40 + cached * 0.10 + usage.output_tokens * 1.60) / 1_000_000
    print(f"Input: {usage.input_tokens} | Cached input: {cached} | Output: {usage.output_tokens}")
    print(f"Total: {usage.total_tokens} | Estimated text cost: ${usd:.6f} | Time: {elapsed:.2f}s")


def main():
    load_dotenv(Path(__file__).with_name(".env"), override=True)
    if not os.getenv("OPENAI_API_KEY", "").strip():
        raise SystemExit("Set OPENAI_API_KEY in the .env file beside token_lab.py.")
    client = OpenAI()
    brief_rule = "Write a generic training brief without inventing company policies."

    cases = {
        "0": ("Connection check", "Use plain text.", [], "Reply with API CONNECTED.", 32),
        "1": ("Full history", RULE, HISTORY, QUESTION, 64),
        "2": ("Recent history only", RULE, HISTORY[-4:], QUESTION, 64),
        "3": ("Relevant record only", RULE, [FACT], QUESTION, 64),
        "4": ("Short output budget", brief_rule, [], BRIEF, 24),
        "5": ("Larger output budget", brief_rule, [], BRIEF, 650),
    }

    print(f"OpenAI model: {MODEL}")
    while True:
        print("\n0 Connect | 1 Full history | 2 Recent history | 3 Relevant record")
        print("4 Short output | 5 Larger output | Q Quit")
        choice = input("Choose a run: ").strip().lower()
        if choice == "q":
            break
        if choice not in cases:
            print("Choose 0 through 5, or Q.")
            continue

        label, instructions, records, question, output_cap = cases[choice]
        print(f"\n{label} | Records sent: {len(records)} | Output cap: {output_cap}")
        try:
            ask(client, instructions, records, question, output_cap)
        except OpenAIError as error:
            status = getattr(error, "status_code", None)
            print(f"OpenAI request failed ({status or type(error).__name__}).")
            print("Check your connection, API project billing, and model access.")


if __name__ == "__main__":
    main()
