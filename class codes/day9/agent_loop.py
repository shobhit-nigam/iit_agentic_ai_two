import json

from ai import respond, pretty


def run_agent(role, task, tools, functions, max_turns=12,
              initial_quote=None, required_rejected_plan=None, require_specialists=False):
    """A bounded loop: ask, act, observe, repeat."""
    history = [{"role": "user", "content": task}]
    latest_quote = initial_quote
    saw_rejection = bool(
        initial_quote
        and initial_quote.get("approved") is False
        and initial_quote.get("selection") == required_rejected_plan
    )
    specialists_used = set()
    specialist_names = {"ask_venue_agent", "ask_food_agent", "ask_entertainment_agent"}
    last_specialist_choices = {}
    fields = {"ask_venue_agent": "venue", "ask_food_agent": "meal",
              "ask_entertainment_agent": "activity"}

    for turn in range(1, max_turns + 1):
        print(f"\n--- MANAGER TURN {turn}/{max_turns} ---", flush=True)
        response = respond(role, history, tools=tools, parallel_tool_calls=False)
        history += response.output

        calls = [item for item in response.output if item.type == "function_call"]

        if not calls:
            if not response.output_text:
                print("[STOP] Model returned no usable reply.")
                return None, ""
            valid = latest_quote and latest_quote.get("approved", False)
            revised = required_rejected_plan is None or saw_rejection
            delegated = not require_specialists or (
                specialist_names <= specialists_used
                and latest_quote
                and latest_quote.get("selection") == last_specialist_choices
            )
            if valid and revised and delegated:
                return latest_quote, response.output_text
            # Never accept only a persuasive model answer.
            print("[SYSTEM] No verified proposal yet. Asking manager to continue.")
            history.append({"role": "user", "content":
                "Continue using tools. You must obtain an approved quote, after any "
                "required revisions and specialist consultations. If a preferred quote must "
                "be checked first, ensure it has been checked. If specialists are "
                "required, quote their latest recommended IDs exactly."})
            continue

        for call in calls:
            print("[ACTION]", call.name, call.arguments, flush=True)
            try:
                arguments = json.loads(call.arguments)
                if call.name not in functions:
                    raise ValueError("Tool is not permitted")
                result = functions[call.name](**arguments)
            except (TypeError, ValueError, KeyError) as error:
                result = {"error": str(error)}

            print("[OBSERVATION]", pretty(result), flush=True)

            if call.name == "check_plan":
                latest_quote = result
                if (result.get("approved") is False
                        and result.get("selection") == required_rejected_plan):
                    saw_rejection = True
            if call.name in specialist_names and "choice" in result:
                specialists_used.add(call.name)
                last_specialist_choices[fields[call.name]] = result["choice"]

            history.append({
                "type": "function_call_output",
                "call_id": call.call_id,
                "output": json.dumps(result),
            })

    print("\n[STOP] Turn limit reached. No verified final proposal delivered.")
    return None, ""


def show_verified_quote(quote, answer):
    if not quote:
        return
    print("\n=== MODEL SUMMARY (review alongside verified quote) ===")
    print(answer or "(No model summary)")
    print("\n=== VERIFIED QUOTE (source of truth) ===")
    print(pretty(quote))
