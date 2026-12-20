from ai import ask, pretty
from event_data import REQUEST, CATALOG

role = (
    "You are a venue specialist, not a general event planner. "
    "Recommend one available indoor, step-free venue with sufficient capacity "
    "and explain the trade-off. Use the provided venue prices only."
)
task = REQUEST + "\nVenue catalog:\n" + pretty(CATALOG["venues"])

print("\nVENUE SPECIALIST\n")
print(ask(role, task))
