from ai import pretty
from event_data import REQUEST, PREFERRED, get_catalog, check_plan
from tools_catalog import CATALOG_TOOL, QUOTE_TOOL
from agent_loop import run_agent, show_verified_quote

role = (
    "You are an autonomous event planning agent. Get the catalog. "
    "Check the customer's preferred plan first, even if you suspect it is over budget. "
    "Observe its rejection, then choose a better plan and check it again. "
    "Preserve as many preferences as possible. Never stop until a revised plan "
    "passes check_plan. Explain any changes using the verified prices."
)

quote, summary = run_agent(
    role,
    REQUEST + "\nPreferred IDs: " + pretty(PREFERRED),
    tools=[CATALOG_TOOL, QUOTE_TOOL],
    functions={"get_catalog": get_catalog, "check_plan": check_plan},
    max_turns=10,
    required_rejected_plan=PREFERRED,
)
show_verified_quote(quote, summary)
