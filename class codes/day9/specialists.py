from ai import choose, pretty
from event_data import REQUEST, CATALOG


def specialist(role, category, brief):
    catalog = CATALOG[category]
    selection = choose(
        role + " Select one valid catalog ID. Respect the customer and brief.",
        REQUEST + "\nManager brief: " + brief + "\nOptions:\n" + pretty(catalog),
        catalog.keys(),
    )
    return {"choice": selection, "details": catalog[selection]}


def venue_agent(brief):
    return specialist(
        "You are a venue specialist. Enforce capacity, availability and step-free access.",
        "venues", brief,
    )


def food_agent(brief):
    return specialist(
        "You are a catering specialist. Ensure vegetarian options are available.",
        "meals", brief,
    )


def entertainment_agent(brief):
    return specialist(
        "You are an entertainment specialist. Ensure child-friendly entertainment.",
        "entertainment", brief,
    )
