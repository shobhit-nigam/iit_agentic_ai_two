from ai import ask, choose, pretty
from event_data import REQUEST, CATALOG

ROLES = {
    "venue": "You are a venue specialist. Use only the given venue catalog.",
    "food": "You are a catering specialist. Use only the given meal catalog.",
    "entertainment": "You are an entertainment specialist. Use only the given activity catalog.",
}
CATEGORIES = {"venue": "venues", "food": "meals", "entertainment": "entertainment"}

question = input("Ask about venue, food or entertainment: ").strip()
question = question or "Can the vegetarians have something special to eat?"

department = choose(
    "Route the question to the most appropriate event department. Do not answer it.",
    question,
    ROLES.keys(),
)
print(f"\n[ROUTER] -> {department.upper()}")

context = pretty(CATALOG[CATEGORIES[department]])
print(ask(ROLES[department], REQUEST + "\nCatalog: " + context + "\nQuestion: " + question))
