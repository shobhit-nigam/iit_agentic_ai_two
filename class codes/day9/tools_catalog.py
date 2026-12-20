# Tool descriptions are contracts that the model reads.
def tool(name, description, properties):
    return {
        "type": "function",
        "name": name,
        "description": description,
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": properties,
            "required": list(properties),
            "additionalProperties": False,
        },
    }


CATALOG_TOOL = tool("get_catalog", "Return the fictional event catalog and exact prices.", {})

QUOTE_TOOL = tool("check_plan", "Calculate and validate a complete event plan.", {
    "venue": {"type": "string", "description": "Exact venue ID from the catalog."},
    "meal": {"type": "string", "description": "Exact meal ID from the catalog."},
    "activity": {"type": "string", "description": "Exact entertainment ID from the catalog."},
})

SPECIALIST_TOOLS = [
    tool("ask_venue_agent", "Ask the venue specialist to recommend a venue.", {
        "brief": {"type": "string", "description": "Goal and relevant feedback for this specialist."}
    }),
    tool("ask_food_agent", "Ask the catering specialist to recommend a meal.", {
        "brief": {"type": "string", "description": "Goal and relevant feedback for this specialist."}
    }),
    tool("ask_entertainment_agent", "Ask the entertainment specialist to recommend an activity.", {
        "brief": {"type": "string", "description": "Goal and relevant feedback for this specialist."}
    }),
]
