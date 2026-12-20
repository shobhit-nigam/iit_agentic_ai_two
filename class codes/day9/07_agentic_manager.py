import json
from pathlib import Path

from ai import ask, pretty
from event_data import REQUEST, PREFERRED, check_plan, get_catalog
from specialists import venue_agent, food_agent, entertainment_agent
from tools_catalog import CATALOG_TOOL, QUOTE_TOOL, SPECIALIST_TOOLS
from agent_loop import run_agent, show_verified_quote

# Start with the customer's actual preferred quote, not a scripted model answer.
first_quote = check_plan(**PREFERRED)
print("\n[CUSTOMER'S PREFERRED QUOTE]", pretty(first_quote))

role = (
    "You are the manager of an event planning company. Your goal is an approved "
    "proposal meeting all requirements. The first quote was already checked; "
    "if rejected, coordinate a revision. Delegate to ALL three specialists using "
    "their tools. Tell each specialist the requirements, previous choices and "
    "any useful budget constraints. Preserve as many preferences as possible. "
    "Once you have their recommendations, call check_plan with their latest IDs. "
    "If rejected, decide which specialist to consult again; then recheck. "
    "Never claim success without a passing check_plan. End with a concise proposal."
)

quote, summary = run_agent(
    role,
    REQUEST + "\nFirst verified quote:\n" + pretty(first_quote),
    tools=[CATALOG_TOOL, QUOTE_TOOL] + SPECIALIST_TOOLS,
    functions={
        "get_catalog": get_catalog,
        "check_plan": check_plan,
        "ask_venue_agent": venue_agent,
        "ask_food_agent": food_agent,
        "ask_entertainment_agent": entertainment_agent,
    },
    max_turns=16,
    initial_quote=first_quote,
    required_rejected_plan=PREFERRED if not first_quote["approved"] else None,
    require_specialists=True,
)

show_verified_quote(quote, summary)
if quote:
    print("\n[REVIEWER AGENT — advisory feedback]")
    review = ask(
        "You are a critical event reviewer. Summarize the verified requirements and "
        "costs. Mention anything a human should confirm before making a real booking. "
        "Do not change catalog prices or suggest that a reservation has been made.",
        REQUEST + "\nVerified quote:\n" + pretty(quote),
    )
    print(review)
    path = Path(__file__).with_name("final_event_plan.json")
    path.write_text(json.dumps(quote, indent=2), encoding="utf-8")
    print(f"\n[SAVED] {path.name} — verified proposal, not a booking.")
else:
    print("\n[NO NEW FILE] No verified proposal from this run. Any existing file is from an earlier run.")
