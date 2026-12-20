import json

from ai import respond, pretty
from event_data import REQUEST, PREFERRED, check_plan
from tools_catalog import QUOTE_TOOL

role = "You are a quote assistant. Calculate the exact preferred plan. Do not estimate."
task = REQUEST + "\nPreferred catalog IDs: " + pretty(PREFERRED)

history = [{"role": "user", "content": task}]

response = respond(
    role, history,
    tools=[QUOTE_TOOL],
    tool_choice={"type": "function", "name": "check_plan"},
    parallel_tool_calls=False,
)

history += response.output
calls = [item for item in response.output if item.type == "function_call"]
if len(calls) != 1 or calls[0].name != "check_plan":
    raise RuntimeError("Expected exactly one quote tool call.")

call = calls[0]
arguments = json.loads(call.arguments)
print("\n[MODEL REQUESTED TOOL]", call.name, pretty(arguments))

if arguments != PREFERRED:
    raise RuntimeError("The model did not request the preferred plan. Run again.")
quote = check_plan(**arguments)
print("\n[PYTHON RETURNED]", pretty(quote))

history.append({
    "type": "function_call_output",
    "call_id": call.call_id,
    "output": json.dumps(quote),
})

answer = respond(role, history, tools=[QUOTE_TOOL], tool_choice="none")
print("\n[MODEL EXPLAINS]\n", answer.output_text)
