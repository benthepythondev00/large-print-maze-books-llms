import hashlib
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import verify  # noqa: E402


class MazeBundleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = verify.load_catalog()
        cls.llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
        cls.full = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")
        cls.twins = {
            name: (ROOT / name).read_text(encoding="utf-8") for name in verify.TWINS
        }

    def test_validation_has_no_errors(self):
        self.assertEqual(verify.collect_errors(), [])

    def test_catalog_pricing_and_editions(self):
        p = self.catalog["pricing"]
        self.assertEqual(p["currency"], "USD")
        self.assertEqual(p["interval"], "one-time")
        self.assertEqual(p["billing_platform"], "Gumroad")
        self.assertFalse(p["subscription"])
        self.assertEqual(p["senior_book_1_pdf"]["price_usd"], 4.99)
        self.assertEqual(p["senior_book_1_pdf"]["status"], "on_sale")
        self.assertEqual(p["senior_book_1_pdf"]["pages"], 106)
        self.assertEqual(p["kids_volumes_1_to_20_pdf"]["price_usd"], 9.99)
        self.assertEqual(p["kids_volumes_1_to_20_pdf"]["volumes"], 20)
        self.assertEqual(p["kids_paperback_amazon"]["price_usd"], 9.99)
        self.assertEqual(p["kids_paperback_amazon"]["asin"], "B0HT59PLXP")
        self.assertEqual(p["kids_paperback_amazon"]["isbn_13"], "9798144321976")
        self.assertEqual(p["senior_book_2_paperback"]["status"], "coming_soon")
        self.assertFalse(p["senior_book_2_paperback"]["on_sale"])
        self.assertIsNone(p["senior_book_2_paperback"]["url"])
        red_lines = " ".join(self.catalog["red_lines"]).lower()
        self.assertIn("coming soon", red_lines)
        self.assertIn("not on sale", red_lines)
        self.assertIn("not hosted", red_lines)
        self.assertEqual(self.catalog["publisher"]["name"], "Big Path Puzzle Press")

    def test_twins_are_unique_self_contained_and_attributed(self):
        hashes = set()
        for name, text in self.twins.items():
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            self.assertNotIn(digest, hashes, f"duplicate twin content: {name}")
            hashes.add(digest)
            self.assertTrue(text.startswith("# Big Path Puzzle Press"), name)
            self.assertEqual(len(re.findall(r"^# ", text, re.M)), 1, name)
            self.assertIn(verify.SENIOR_GUMROAD, text, name)
            self.assertIn(verify.KIDS_GUMROAD, text, name)
            self.assertIn(verify.HUB, text, name)
            self.assertIn(f"Last verified: {verify.SNAPSHOT_DATE}", text, name)
            self.assertGreaterEqual(len(text), 700, name)
            self.assertTrue(any(line.startswith("> ") for line in text.splitlines()[:10]), name)

    def test_llms_txt_indexes_complete_set(self):
        self.assertTrue(self.llms.startswith("# Big Path Puzzle Press Large Print Maze Books\n"))
        self.assertIn("## Core docs", self.llms)
        self.assertIn("## Key facts", self.llms)
        self.assertIn(verify.SENIOR_GUMROAD, self.llms)
        self.assertIn(verify.KIDS_GUMROAD, self.llms)
        self.assertIn("$4.99", self.llms)
        self.assertIn("$9.99", self.llms)
        for name in verify.TWINS:
            self.assertIn(f"{verify.RAW_BASE}/{name}", self.llms)
        for target in ("llms-full.txt", "catalog.json", "README.md"):
            self.assertIn(f"{verify.RAW_BASE}/{target}", self.llms)

    def test_llms_full_matches_renderer(self):
        self.assertEqual(self.full, verify.render_full())
        for name, text in self.twins.items():
            self.assertIn(text.strip(), self.full, name)

    def test_book_catalog_covers_all_titles(self):
        books = self.catalog["books"]
        senior = books["senior"]
        kids = books["kids"]
        self.assertEqual(len(senior), 2)
        self.assertEqual(len(kids), 20)
        self.assertEqual([b["volume"] for b in kids], list(range(1, 21)))
        self.assertEqual([b["seed"] for b in kids], verify.EXPECTED_SEEDS["kids"])
        self.assertEqual([b["seed"] for b in senior], verify.EXPECTED_SEEDS["senior"])
        self.assertEqual(len({b["seed"] for b in kids + senior}), 22)
        gumroad = [b["gumroad_url"] for b in kids + senior if b.get("gumroad_url")]
        self.assertEqual(len(gumroad), 21)
        self.assertEqual(len(set(gumroad)), 21)
        self.assertEqual(books["summary"], {
            "live_pdf_titles": 21,
            "live_paperback_titles": 1,
            "coming_soon_titles": 1,
            "kids_volumes": 20,
            "senior_titles": 2,
        })
        catalog_md = self.twins["book-catalog.md"]
        for book in senior + kids:
            subtitle = book["subtitle"]
            if book in senior:
                subtitle = subtitle.split(": ", 1)[-1]
            self.assertIn(subtitle, catalog_md, book["id"])
            if book.get("gumroad_url"):
                self.assertIn(book["gumroad_url"], catalog_md, book["id"])
        self.assertIn("B0HT59PLXP", catalog_md)
        self.assertIn("No checkout yet", catalog_md)

    def test_senior_and_kids_specs_documented(self):
        specs = self.twins["print-specs.md"]
        for token in (
            "106", "75", "0.92", "0.60", "0.44", "3.2", "page 95", "61",
            "16 point", "26 point", "6 x 8", "12 x 15", "1.19",
            verify.SENIOR_PDF_SHA, verify.KIDS_PDF_SHA,
            verify.SENIOR_SAMPLE_SHA, verify.KIDS_SAMPLE_SHA,
        ):
            self.assertIn(token, specs, token)
        se = self.catalog["specs"]["senior_easy"]
        self.assertEqual(se["maze_pages"], [5, 93])
        self.assertEqual(se["blank_back_pages"], [6, 94])
        self.assertEqual(se["answer_pages"], 12)
        self.assertEqual(se["first_15_mazes_dead_ends"], 46)
        self.assertEqual(se["printable_print_sheets"], 61)
        self.assertEqual(self.catalog["specs"]["senior_medium"]["path_inches"], [0.60, 0.44])
        self.assertEqual(self.catalog["files"]["senior_free_sample_pdf"]["mazes"], [1, 23, 45])
        self.assertEqual(self.catalog["files"]["kids_free_sample_pdf"]["mazes"], [1, 30, 60])

    def test_free_samples_documented(self):
        samples_md = self.twins["free-samples.md"]
        for token in (
            verify.SENIOR_SAMPLE, verify.KIDS_SAMPLE,
            verify.SENIOR_SAMPLE_SHA, verify.KIDS_SAMPLE_SHA,
            "15,497", "91,902", "Maze 1", "Maze 23", "Maze 45", "Maze 30", "Maze 60",
        ):
            self.assertIn(token, samples_md, token)

    def test_generator_documented(self):
        gen_md = self.twins["maze-generator.md"]
        for token in (
            "Senior Easy", "Senior Medium", "Kids 4-6", "Kids 6-8",
            "19 mm", "7 mm", "25 mm", "12 mm", "US Letter", "A4",
            "#senior-easy/letter/123", "no account", "in your own browser",
        ):
            self.assertIn(token, gen_md, token)
        gen = self.catalog["generator"]
        self.assertEqual(gen["paper_sizes"], ["US Letter", "A4"])
        self.assertFalse(gen["account_required"])
        self.assertEqual(gen["output_pages"], 2)
        self.assertEqual(len(gen["presets"]), 4)

    def test_faq_answers_match_catalog(self):
        faq_md = self.twins["faq.md"]
        for entry in self.catalog["faq"]:
            self.assertIn(entry["question"], faq_md)
            self.assertIn(entry["answer"], faq_md)
        self.assertGreaterEqual(len(self.catalog["faq"]), 12)
        for entry in self.catalog["faq"]:
            self.assertTrue(entry["answer"].strip())
            self.assertGreater(len(entry["answer"]), 80)

    def test_license_documented(self):
        lic = self.twins["license-and-use.md"]
        self.assertIn("household or your own group", lic)
        self.assertIn("do not resell or share the file", lic)
        self.assertIn("personal, classroom and care-home", lic)
        self.assertIn("MIT", lic)
        self.assertIn("Big Path Puzzle Press", lic)
        self.assertIn("does not grant rights", lic)

    def test_attribution_and_no_dead_hosts(self):
        for name, text in list(self.twins.items()) + [("README.md", self.readme), ("llms.txt", self.llms)]:
            self.assertIn("benthepythondev.gumroad.com/l/jtjdk", text, name)
            self.assertIn("benthepythondev.gumroad.com/l/iswvil", text, name)
        for path in ROOT.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".txt", ".json"}:
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("github.io", text, path.name)
                self.assertNotIn("146-59-68-85", text, path.name)
                self.assertNotIn("listingrail.com", text, path.name)
                self.assertNotIn("\u2014", text, path.name)
                self.assertNotIn("\u2013", text, path.name)
            elif path.is_file() and path.suffix == ".py":
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("\u2014", text, path.name)
                self.assertNotIn("\u2013", text, path.name)

    def test_readme_and_scripts_present(self):
        self.assertTrue((ROOT / "scripts" / "verify.py").is_file())
        self.assertTrue((ROOT / "LICENSE").is_file())
        self.assertIn("python3 -m unittest discover -s tests -v", self.readme)
        self.assertIn("python3 scripts/verify.py --check", self.readme)
        self.assertIn("python3 scripts/verify.py --write", self.readme)
        self.assertIn("not needed", self.readme)
        self.assertIn("Google", self.readme)
        compile((ROOT / "scripts" / "verify.py").read_text(encoding="utf-8"), "verify.py", "exec")


if __name__ == "__main__":
    unittest.main()
