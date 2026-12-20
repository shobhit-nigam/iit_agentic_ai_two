from ai import ask
from event_data import REQUEST

answer = ask(
    "You are a friendly event consultant. Give a creative plan in 100 words. "
    "Mark any invented prices as estimates.",
    REQUEST,
)
print("\nEVENT CONSULTANT\n")
print(answer)

#answer = ask(role, task) 