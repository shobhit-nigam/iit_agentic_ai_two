"""Offline unit tests for the control loop. No API calls or classroom mock mode."""
import io
import json
import unittest
from contextlib import redirect_stdout
from types import SimpleNamespace
from unittest.mock import patch

from event_data import PREFERRED, check_plan
from agent_loop import run_agent

REVISED = {"venue": "garden_room", "meal": "buffet", "activity": "magic"}


def call(name, **arguments):
    return SimpleNamespace(
        output=[SimpleNamespace(type="function_call", name=name,
                                arguments=json.dumps(arguments), call_id="test-id")],
        output_text="",
    )


def final():
    return SimpleNamespace(output=[], output_text="My plan is ready.")


class TestLoop(unittest.TestCase):
    def execute(self, responses, functions=None, **options):
        with patch("agent_loop.respond", side_effect=responses), redirect_stdout(io.StringIO()):
            return run_agent(
                "Test role", "Test task", [],
                functions or {"check_plan": check_plan}, **options,
            )

    def test_rejection_then_revision(self):
        result, _ = self.execute(
            [call("check_plan", **PREFERRED), call("check_plan", **REVISED), final()],
            max_turns=3, required_rejected_plan=PREFERRED,
        )
        self.assertEqual(result["total"], 1450)

    def test_unverified_claim_rejected(self):
        result, _ = self.execute([final(), final()], max_turns=2)
        self.assertIsNone(result)

    def test_cannot_skip_rejected_preferred_plan(self):
        result, _ = self.execute(
            [call("check_plan", **REVISED), final()],
            max_turns=2, required_rejected_plan=PREFERRED,
        )
        self.assertIsNone(result)

    def test_cannot_skip_specialists(self):
        result, _ = self.execute(
            [call("check_plan", **REVISED), final()],
            max_turns=2, require_specialists=True,
        )
        self.assertIsNone(result)

    def test_delegation_and_verified_quote(self):
        funcs = {
            "ask_venue_agent": lambda brief: {"choice": "garden_room"},
            "ask_food_agent": lambda brief: {"choice": "buffet"},
            "ask_entertainment_agent": lambda brief: {"choice": "magic"},
            "check_plan": check_plan,
        }
        result, _ = self.execute(
            [call("ask_venue_agent", brief="Reduce costs"),
             call("ask_food_agent", brief="Preserve buffet"),
             call("ask_entertainment_agent", brief="Preserve magic"),
             call("check_plan", **REVISED), final()],
            functions=funcs, initial_quote=check_plan(**PREFERRED),
            required_rejected_plan=PREFERRED, require_specialists=True, max_turns=5,
        )
        self.assertTrue(result["approved"])

    def test_cannot_override_specialist_selection(self):
        funcs = {
            "ask_venue_agent": lambda brief: {"choice": "garden_room"},
            "ask_food_agent": lambda brief: {"choice": "buffet"},
            "ask_entertainment_agent": lambda brief: {"choice": "magic"},
            "check_plan": check_plan,
        }
        different = {"venue": "community_hall", "meal": "buffet", "activity": "magic"}
        result, _ = self.execute(
            [call("ask_venue_agent", brief="Reduce costs"),
             call("ask_food_agent", brief="Preserve buffet"),
             call("ask_entertainment_agent", brief="Preserve magic"),
             call("check_plan", **different), final()],
            functions=funcs, require_specialists=True, max_turns=5,
        )
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
