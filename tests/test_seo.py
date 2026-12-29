import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def page(name):
    return (ROOT / name).read_text(encoding="utf-8")


def title(name):
    return re.search(r"<title>(.*?)</title>", page(name)).group(1)


class SearchIntentTests(unittest.TestCase):
    def test_titles_use_the_words_people_search_for(self):
        self.assertIn("ADHD Test for Adults", title("assessment.html"))
        self.assertIn("Symptoms", title("adhd-in-women.html"))
        for word in ("Referral", "Cost", "Waiting"):
            self.assertIn(word, title("adhd-assessment-ireland.html"))
        self.assertIn("ADHD Test", title("index.html"))

    def test_test_page_still_says_it_is_not_a_diagnosis(self):
        self.assertIn("Not a diagnosis", page("assessment.html"))

    def test_pages_answer_the_searched_questions(self):
        self.assertIn("<h2>ADHD symptoms in women</h2>", page("adhd-in-women.html"))
        ie = page("adhd-assessment-ireland.html")
        self.assertIn("<h2>How do adults get referred in Ireland?</h2>", ie)
        self.assertIn("<h2>How much does it cost and how long is the wait?</h2>", ie)

    def test_cost_section_shows_in_person_prices_without_competitor_links(self):
        ie = page("adhd-assessment-ireland.html")
        self.assertIn("\u20ac1,000 to \u20ac1,500", ie)
        for gone in ("\u20ac440", "adhdpoint.ie", "veramentalhealth.ie"):
            self.assertNotIn(gone, ie)

    def test_referral_and_wait_wording_is_complete(self):
        ie = page("adhd-assessment-ireland.html")
        self.assertIn("local adult mental health team", ie)
        self.assertIn("some areas are not taking new GP referrals", ie)


if __name__ == "__main__":
    unittest.main()
