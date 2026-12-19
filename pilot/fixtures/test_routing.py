import unittest

from routing import classify, priority


class RoutingTests(unittest.TestCase):
    def test_server_terms(self):
        for item in ("servere", "serverpark", "SERVERDRIFT"):
            with self.subTest(item=item):
                self.assertEqual(classify(f"Vi trenger nye {item}"), "hosting")

    def test_serving_equipment(self):
        for item in ("serveringsvogner", "serveringsbrett"):
            with self.subTest(item=item):
                self.assertIsNone(classify(f"Vi trenger nye {item}"))

    def test_valid_priority(self):
        self.assertEqual(priority("1"), 1)
        self.assertEqual(priority("7"), 7)

    def test_invalid_priority(self):
        for rank in ("0", "-1"):
            with self.subTest(rank=rank):
                with self.assertRaisesRegex(ValueError, "priority starts at one"):
                    priority(rank)
        with self.assertRaises(ValueError):
            priority("unknown")
