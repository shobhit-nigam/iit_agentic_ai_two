# Fictional classroom catalog. Prices are whole US dollars.
EVENT = {
    "guests": 25,
    "budget": 1500,
    "vegetarian_required": True,
    "step_free_required": True,
    "child_friendly_required": True,
}

REQUEST = (
    f"Plan a surprise birthday party for {EVENT['guests']} guests, including children, "
    f"vegetarians and elderly guests. Budget: ${EVENT['budget']:,}. Use an indoor, "
    "step-free venue, catering with vegetarian options and child-friendly entertainment. "
    "The customer prefers the Grand Ballroom, Celebration Buffet and Magic Show. "
    "Keep these preferences where possible, but never break the requirements."
)

CATALOG = {
    "venues": {
        "ballroom": {"name": "Grand Ballroom", "cost": 850, "capacity": 80,
                     "step_free": True, "available": True},
        "garden_room": {"name": "Garden Room (indoors)", "cost": 450, "capacity": 35,
                        "step_free": True, "available": True},
        "community_hall": {"name": "Community Hall", "cost": 300, "capacity": 50,
                           "step_free": True, "available": True},
        "loft": {"name": "Studio Loft", "cost": 250, "capacity": 30,
                 "step_free": False, "available": True},
    },
    "meals": {
        "buffet": {"name": "Celebration Buffet", "per_guest": 28, "vegetarian": True},
        "pizza": {"name": "Pizza Party", "per_guest": 16, "vegetarian": True},
        "bbq": {"name": "BBQ Platter", "per_guest": 19, "vegetarian": False},
    },
    "entertainment": {
        "magic": {"name": "Magic Show", "cost": 300, "child_friendly": True},
        "games": {"name": "Family Games", "cost": 100, "child_friendly": True},
        "comedy": {"name": "Adult Comedy", "cost": 150, "child_friendly": False},
    },
}

PREFERRED = {"venue": "ballroom", "meal": "buffet", "activity": "magic"}


def check_plan(venue, meal, activity):
    """Use catalog prices and hard requirements, never model estimates."""
    v = CATALOG["venues"].get(venue)
    m = CATALOG["meals"].get(meal)
    a = CATALOG["entertainment"].get(activity)

    if not all((v, m, a)):
        return {"approved": False, "issues": ["Unknown catalog ID."]}

    food_cost = m["per_guest"] * EVENT["guests"]
    total = v["cost"] + food_cost + a["cost"]
    remaining = EVENT["budget"] - total
    issues = []

    if remaining < 0:
        issues.append(f"Over budget by ${-remaining}.")
    if not v["available"]:
        issues.append("Venue is unavailable.")
    if v["capacity"] < EVENT["guests"]:
        issues.append("Venue capacity is too small.")
    if EVENT["step_free_required"] and not v["step_free"]:
        issues.append("Venue is not step-free.")
    if EVENT["vegetarian_required"] and not m["vegetarian"]:
        issues.append("Meal has no vegetarian option.")
    if EVENT["child_friendly_required"] and not a["child_friendly"]:
        issues.append("Entertainment is not child-friendly.")

    return {
        "approved": not issues,
        "selection": {"venue": venue, "meal": meal, "activity": activity},
        "names": {"venue": v["name"], "meal": m["name"], "activity": a["name"]},
        "costs": {"venue": v["cost"], "food": food_cost, "entertainment": a["cost"]},
        "total": total,
        "budget": EVENT["budget"],
        "remaining": remaining,
        "issues": issues,
    }


def get_catalog():
    return CATALOG
