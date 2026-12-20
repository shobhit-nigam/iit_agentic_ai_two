from ai import ask, pretty
from event_data import REQUEST, check_plan
from specialists import venue_agent, food_agent, entertainment_agent

print("\n[MANAGER] Delegating in a fixed order...")

venue = venue_agent("Select the customer's preferred venue if it meets venue requirements.")
print("[VENUE AGENT]", pretty(venue))

food = food_agent("Choose the customer's preferred food if it meets dietary requirements.")
print("[FOOD AGENT]", pretty(food))

activity = entertainment_agent("Choose the customer's preferred entertainment if appropriate.")
print("[ENTERTAINMENT AGENT]", pretty(activity))

quote = check_plan(venue["choice"], food["choice"], activity["choice"])
print("\n[BUDGET AND REQUIREMENTS CHECK]", pretty(quote))

review = ask(
    "You are a skeptical event reviewer. Use only the verified quote. "
    "If not approved, explain the issue and suggest which department should revise its choice. "
    "Do not claim it is approved.",
    REQUEST + "\nQuote:\n" + pretty(quote),
)
print("\n[REVIEWER AGENT]\n", review)
print("\n[STATUS]", "APPROVED BY RULES" if quote["approved"] else "NEEDS REVISION")
