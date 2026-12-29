import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class CommunityHonestyTests(unittest.TestCase):
    page = (ROOT / "community.html").read_text(encoding="utf-8")

    def test_no_invented_member_posts(self):
        for invented in ("finally_understood", "quietly_struggling", "anon8472",
                         "interview_anxiety", "remote_worker_adhd"):
            self.assertNotIn(invented, self.page)

    def test_visitors_are_not_shown_developer_setup_text(self):
        self.assertNotIn("Add COMMUNITY_BIN_ID", self.page)


if __name__ == "__main__":
    unittest.main()
