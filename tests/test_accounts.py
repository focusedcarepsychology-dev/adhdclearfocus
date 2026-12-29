import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class AccountCardTests(unittest.TestCase):
    page = (ROOT / "app.html").read_text(encoding="utf-8")

    def test_sign_up_card_is_hidden_until_accounts_are_switched_on(self):
        card = next(l for l in self.page.splitlines() if 'id="accountCard"' in l)
        self.assertIn("display:none", card)
        self.assertIn("fetch('/api/auth')", self.page)


if __name__ == "__main__":
    unittest.main()
