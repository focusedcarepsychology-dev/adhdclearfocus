"""Run: python -m unittest discover tests"""
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


class PaidReportTests(unittest.TestCase):
    def test_delivery_function_imports_the_way_vercel_runs_it(self):
        # Vercel puts the project root ahead of api/ on the import path.
        code = (
            "import sys, runpy; sys.path.insert(0, sys.argv[1]);"
            "runpy.run_path(sys.argv[1] + '/api/webhook.py')"
        )
        done = subprocess.run([sys.executable, "-c", code, str(ROOT)],
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_report_is_a_pdf(self):
        sys.path.insert(0, str(ROOT / "api"))
        from generate_report import build_report
        keys = ["inattention", "hyperactivity", "executive", "emotional", "working_memory",
                "time", "hyperfocus", "rsd", "developmental", "impact"]
        pdf = build_report(name="Your ADHDclearfocus Profile", age_group="Adult", level="Elevated",
                           total_pct=75, asrs_flag=True, asrs_count=6,
                           pcts={k: 75 for k in keys}, loyalty_code="ACF-TEST-0000")
        self.assertEqual(pdf.read(5), b"%PDF-")

    def test_results_page_offers_email_not_online_booking(self):
        page = (ROOT / "assessment.html").read_text(encoding="utf-8")
        self.assertNotIn("book-consultation", page)
        self.assertIn("mailto:admin@focusedcarepsychology.org", page)

    def test_price_is_shown_before_payment(self):
        page = (ROOT / "assessment.html").read_text(encoding="utf-8")
        self.assertIn("Pay €49 securely", page)


if __name__ == "__main__":
    unittest.main()
