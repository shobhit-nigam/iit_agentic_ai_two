import unittest

from event_data import PREFERRED, check_plan


class TestEventData(unittest.TestCase):
    def test_preferred_plan_rejected(self):
        quote = check_plan(**PREFERRED)
        self.assertEqual(quote["total"], 1850)
        self.assertEqual(quote["remaining"], -350)
        self.assertFalse(quote["approved"])

    def test_one_change_passes(self):
        quote = check_plan("garden_room", "buffet", "magic")
        self.assertEqual(quote["total"], 1450)
        self.assertEqual(quote["remaining"], 50)
        self.assertTrue(quote["approved"])

    def test_cheap_venue_not_accessible(self):
        quote = check_plan("loft", "pizza", "games")
        self.assertFalse(quote["approved"])
        self.assertIn("Venue is not step-free.", quote["issues"])

    def test_vegetarian_and_kids_rules(self):
        quote = check_plan("community_hall", "bbq", "comedy")
        self.assertFalse(quote["approved"])
        self.assertIn("Meal has no vegetarian option.", quote["issues"])
        self.assertIn("Entertainment is not child-friendly.", quote["issues"])

    def test_unknown_id_rejected(self):
        self.assertFalse(check_plan("fake", "pizza", "magic")["approved"])


if __name__ == "__main__":
    unittest.main()
