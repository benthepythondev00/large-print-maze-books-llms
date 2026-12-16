#!/usr/bin/env python3
"""Validate the Big Path Puzzle Press large print maze books llms.txt bundle.

Usage:
    python3 scripts/verify.py --check   validate committed files (default)
    python3 scripts/verify.py --write   rebuild llms-full.txt from the Markdown twins
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/benthepythondev00/large-print-maze-books-llms"
RAW_BASE = "https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main"
HUB = "https://bigpathpuzzles.pages.dev/"
KIDS_PAGE = HUB + "mazes-for-kids-ages-4-8/"
SENIOR_PAGE = HUB + "large-print-mazes-for-adults/"
GEN_PAGE = HUB + "large-print-maze-generator/"
SITE_LLMS = HUB + "llms.txt"
KIDS_SAMPLE = HUB + "samples/big-mazes-for-kids-free-sample.pdf"
SENIOR_SAMPLE = HUB + "samples/large-print-mazes-free-sample.pdf"
SENIOR_GUMROAD = "https://benthepythondev.gumroad.com/l/jtjdk"
KIDS_GUMROAD = "https://benthepythondev.gumroad.com/l/iswvil"
AMAZON = "https://www.amazon.com/dp/B0HT59PLXP"
SNAPSHOT_DATE = "2026-12-16"
SOURCE_COMMIT = "8c3d713"
TWINS = (
    "overview.md",
    "pricing.md",
    "print-specs.md",
    "book-catalog.md",
    "free-samples.md",
    "maze-generator.md",
    "quickstart.md",
    "license-and-use.md",
    "faq.md",
)
TEXT_SUFFIXES = {".md", ".txt", ".json", ".py"}
FORBIDDEN_TEXT = (
    "github.io",
    "146-59-68-85",
    "listingrail.com",
    "TODO",
    "TBD",
    "lorem ipsum",
)
URL_RE = re.compile(r"https://[^\s)\"'<>\]\[]+")
SHA_RE = re.compile(r"^[a-f0-9]{64}$")
GUMROAD_RE = re.compile(r"^https://benthepythondev\.gumroad\.com/l/[a-z0-9]+$")
SENIOR_PDF_SHA = "6c0017fad82f6453a31f72a8e75ebc3f5bec422182249c0be11f2dc0144538a8"
KIDS_PDF_SHA = "3b9dc498be550e64c81db322604b3ceaae82c59bb58d365a930eb031ef3b961e"
SENIOR_SAMPLE_SHA = "277f24cadfbdd5bfaaf8cc436c0aa2e65fd5dc6c424541ca216e7359e04a42c5"
KIDS_SAMPLE_SHA = "337c9d7f5c9fa60d7b756a405c320a916bf4b593f7379f8b8cb1ad3ddde85a80"
TWIN_FOOTER = f"Snapshot: {SNAPSHOT_DATE} (maze source commit {SOURCE_COMMIT})"
EXPECTED_SEEDS = {
    "kids": [
        5022, 724244, 770611, 565175, 752407, 647545, 739498, 336926,
        296646, 260774, 380228, 152858, 317783, 477029, 331923, 274641,
        419899, 359365, 606004, 358593,
    ],
    "senior": [6145, 8317],
}


def load_catalog() -> dict:
    return json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))


def render_full() -> str:
    header = (
        "# Big Path Puzzle Press Large Print Maze Books: Complete Machine-Readable Reference\n\n"
        f"> Generated from the Markdown twins in this repository. Snapshot: {SNAPSHOT_DATE} "
        f"(maze source commit {SOURCE_COMMIT}). Publisher page: {HUB}\n\n"
        "---\n\n"
    )
    body = "\n\n---\n\n".join(
        (ROOT / name).read_text(encoding="utf-8").strip() for name in TWINS
    )
    return header + body + "\n"


def _gumroad_urls(catalog: dict) -> set[str]:
    urls = {SENIOR_GUMROAD, KIDS_GUMROAD}
    for line in ("senior", "kids"):
        for book in catalog.get("books", {}).get(line, []):
            if book.get("gumroad_url"):
                urls.add(book["gumroad_url"])
    return urls


def _is_allowed_external(url: str, gumroad_urls: set[str]) -> bool:
    clean = url.rstrip(".,;:")
    base = clean.split("#", 1)[0].split("?", 1)[0]
    return (
        base == HUB
        or base.startswith(HUB)
        or base in (
            AMAZON,
            REPO_URL,
            REPO_URL + ".git",
            RAW_BASE,
        )
        or base in gumroad_urls
        or GUMROAD_RE.fullmatch(base) is not None
        or base.startswith(REPO_URL + "/")
        or base.startswith(RAW_BASE + "/")
    )


def collect_errors() -> list[str]:
    errors: list[str] = []

    def require(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    try:
        catalog = load_catalog()
    except Exception as exc:  # noqa: BLE001
        return [f"catalog.json is invalid JSON: {exc}"]

    require(catalog.get("schema_version") == 1, "catalog schema_version must be 1")
    require(catalog.get("snapshot_date") == SNAPSHOT_DATE, "catalog snapshot_date mismatch")
    require(catalog.get("source", {}).get("commit") == SOURCE_COMMIT, "source commit mismatch")

    publisher = catalog.get("publisher", {})
    require(publisher.get("name") == "Big Path Puzzle Press", "publisher name mismatch")
    require(publisher.get("copyright_year") == 2026, "copyright year must be 2026")
    require(publisher.get("hub_url") == HUB, "publisher hub mismatch")
    require(publisher.get("docs_repo") == REPO_URL, "docs repo mismatch")
    require(publisher.get("docs_raw_base") == RAW_BASE, "docs raw base mismatch")

    links = catalog.get("links", {})
    expected_links = {
        "hub": HUB,
        "kids_page": KIDS_PAGE,
        "senior_page": SENIOR_PAGE,
        "generator_page": GEN_PAGE,
        "site_llms_txt": SITE_LLMS,
        "kids_sample_pdf": KIDS_SAMPLE,
        "senior_sample_pdf": SENIOR_SAMPLE,
        "senior_gumroad": SENIOR_GUMROAD,
        "kids_gumroad": KIDS_GUMROAD,
        "kids_amazon": AMAZON,
        "docs_repo": REPO_URL,
        "docs_raw_base": RAW_BASE,
    }
    for key, value in expected_links.items():
        require(links.get(key) == value, f"links.{key} mismatch")

    pricing = catalog.get("pricing", {})
    require(pricing.get("currency") == "USD", "pricing currency must be USD")
    require(pricing.get("interval") == "one-time", "pricing interval must be one-time")
    require(pricing.get("billing_platform") == "Gumroad", "billing platform must be Gumroad")
    require(pricing.get("subscription") is False, "subscription must be false")
    senior_pdf = pricing.get("senior_book_1_pdf", {})
    require(senior_pdf.get("price_usd") == 4.99, "senior Book 1 price must be 4.99")
    require(senior_pdf.get("pages") == 106, "senior Book 1 pages must be 106")
    require(senior_pdf.get("mazes") == 45, "senior Book 1 mazes must be 45")
    require(senior_pdf.get("status") == "on_sale", "senior Book 1 must be on sale")
    require(senior_pdf.get("url") == SENIOR_GUMROAD, "senior Book 1 URL mismatch")
    kids_pdf = pricing.get("kids_volumes_1_to_20_pdf", {})
    require(kids_pdf.get("price_usd") == 9.99, "kids PDF price must be 9.99")
    require(kids_pdf.get("pages") == 75, "kids PDF pages must be 75")
    require(kids_pdf.get("mazes") == 60, "kids PDF mazes must be 60")
    require(kids_pdf.get("volumes") == 20, "kids PDF volumes must be 20")
    require(kids_pdf.get("status") == "on_sale", "kids PDF must be on sale")
    paperback = pricing.get("kids_paperback_amazon", {})
    require(paperback.get("price_usd") == 9.99, "kids paperback price must be 9.99")
    require(paperback.get("pages") == 75, "kids paperback pages must be 75")
    require(paperback.get("asin") == "B0HT59PLXP", "kids paperback ASIN mismatch")
    require(paperback.get("isbn_13") == "9798144321976", "kids paperback ISBN mismatch")
    require(paperback.get("url") == AMAZON, "kids paperback URL mismatch")
    require(paperback.get("status") == "on_sale", "kids paperback status must be on_sale")
    coming = pricing.get("senior_book_2_paperback", {})
    require(coming.get("status") == "coming_soon", "Book 2 status must be coming_soon")
    require(coming.get("on_sale") is False, "Book 2 must not be on sale")
    require(coming.get("url") is None, "Book 2 must not have a URL")
    require(coming.get("price_usd") == 9.99, "Book 2 planned price must be 9.99")
    require(pricing.get("free_samples", {}).get("price_usd") == 0.0, "free samples price must be 0")
    require(pricing.get("free_samples", {}).get("pages_each") == 6, "free samples pages must be 6")
    require(pricing.get("maze_generator", {}).get("price_usd") == 0.0, "generator price must be 0")

    specs = catalog.get("specs", {})
    require(specs.get("trim_inches") == [8.5, 11.0], "trim size must be 8.5 x 11")
    require(specs.get("ink") == "black", "ink must be black")
    require(specs.get("paper") == "white", "paper must be white")
    require(specs.get("gray_shading") is False, "gray_shading must be false")
    require(specs.get("vector") is True, "vector must be true")
    se = specs.get("senior_easy", {})
    require(se.get("pages") == 106, "senior_easy pages must be 106")
    require(se.get("front_pages") == 4, "senior_easy front_pages must be 4")
    require(se.get("mazes") == 45, "senior_easy mazes must be 45")
    require(se.get("maze_pages") == [5, 93], "senior_easy maze_pages mismatch")
    require(se.get("blank_back_pages") == [6, 94], "senior_easy blank_back_pages mismatch")
    require(se.get("answer_pages") == 12, "senior_easy answer_pages must be 12")
    require(se.get("answer_start_page") == 95, "senior_easy answer_start_page must be 95")
    require(se.get("answers_per_page") == 4, "senior_easy answers_per_page must be 4")
    require(se.get("columns") == [6, 9], "senior_easy columns mismatch")
    require(se.get("path_inches") == [0.92, 0.60], "senior_easy path_inches mismatch")
    require(se.get("wall_pt") == 3.2, "senior_easy wall_pt must be 3.2")
    require(se.get("seed") == 6145, "senior_easy seed must be 6145")
    require(se.get("first_15_mazes_dead_ends") == 46, "senior_easy dead ends must be 46")
    require(se.get("printable_print_sheets") == 61, "senior_easy print sheets must be 61")
    sm = specs.get("senior_medium", {})
    require(sm.get("pages") == 106, "senior_medium pages must be 106")
    require(sm.get("mazes") == 45, "senior_medium mazes must be 45")
    require(sm.get("columns") == [9, 12], "senior_medium columns mismatch")
    require(sm.get("path_inches") == [0.60, 0.44], "senior_medium path_inches mismatch")
    require(sm.get("wall_pt") == 3.2, "senior_medium wall_pt must be 3.2")
    require(sm.get("seed") == 8317, "senior_medium seed must be 8317")
    require(sm.get("status") == "coming_soon", "senior_medium status must be coming_soon")
    ks = specs.get("kids", {})
    require(ks.get("pages") == 75, "kids pages must be 75")
    require(ks.get("mazes") == 60, "kids mazes must be 60")
    require(ks.get("answer_pages") == 15, "kids answer_pages must be 15")
    require(ks.get("grid_cells") == ["6 x 8", "12 x 15"], "kids grid_cells mismatch")
    require(ks.get("path_inches") == [1.0, 0.5], "kids path_inches mismatch")
    require(ks.get("seed") == 5022, "kids seed must be 5022")

    books = catalog.get("books", {})
    senior = books.get("senior", [])
    kids = books.get("kids", [])
    require(len(senior) == 2, "expected 2 senior titles")
    require(len(kids) == 20, "expected 20 kids volumes")
    require([b.get("volume") for b in kids] == list(range(1, 21)), "kids volumes must be 1 to 20")
    require([b.get("seed") for b in kids] == EXPECTED_SEEDS["kids"], "kids seeds mismatch")
    require([b.get("seed") for b in senior] == EXPECTED_SEEDS["senior"], "senior seeds mismatch")
    require(len({b["seed"] for b in kids + senior}) == 22, "all 22 seeds must be unique")
    require([b.get("id") for b in senior] == ["senior-book-1-easy", "senior-book-2-medium"], "senior ids mismatch")
    require([b.get("id") for b in kids] == [f"kids-volume-{n}" for n in range(1, 21)], "kids ids mismatch")
    live_gumroad: list[str] = []
    for b in senior:
        if b["status"] == "on_sale":
            require(b.get("gumroad_url") == SENIOR_GUMROAD, "senior Book 1 row URL mismatch")
            require(b.get("price_usd") == 4.99, "senior Book 1 row price mismatch")
            require(b.get("pages") == 106 and b.get("mazes") == 45, "senior Book 1 row counts mismatch")
            live_gumroad.append(b["gumroad_url"])
        else:
            require(b.get("on_sale") is False, "Book 2 row must have on_sale false")
            require(b.get("gumroad_url") is None, "Book 2 row must not have a URL")
            require(b.get("formats") == ["paperback"], "Book 2 row format must be paperback")
            require(b.get("status") == "coming_soon", "Book 2 row status mismatch")
    for b in kids:
        require(b.get("mazes") == 60 and b.get("pages") == 75, f"{b['id']} counts mismatch")
        require(b.get("price_usd") == 9.99, f"{b['id']} price mismatch")
        require(b.get("status") == "on_sale", f"{b['id']} must be on sale")
        require(b.get("trim_inches") == [8.5, 11.0], f"{b['id']} trim mismatch")
        require(b.get("answer_pages") == 15, f"{b['id']} answer pages mismatch")
        require(bool(GUMROAD_RE.fullmatch(b.get("gumroad_url") or "")), f"{b['id']} has an invalid Gumroad URL")
        live_gumroad.append(b["gumroad_url"])
        if b["volume"] == 1:
            require(b.get("gumroad_url") == KIDS_GUMROAD, "kids Volume 1 URL mismatch")
            require(b.get("amazon_url") == AMAZON, "kids Volume 1 Amazon URL mismatch")
            require(b.get("amazon_asin") == "B0HT59PLXP", "kids Volume 1 ASIN mismatch")
            require(b.get("isbn_13") == "9798144321976", "kids Volume 1 ISBN mismatch")
            require(b.get("formats") == ["pdf", "paperback"], "kids Volume 1 formats mismatch")
            require(b.get("path_inches") == [1.0, 0.5], "kids Volume 1 path_inches mismatch")
        else:
            require(b.get("amazon_url") is None, f"{b['id']} must not claim an Amazon paperback")
            require(b.get("formats") == ["pdf"], f"{b['id']} formats must be pdf only")
            require(b.get("path_inches") is None, f"{b['id']} must not claim measured path_inches")
    require(len(live_gumroad) == 21, "expected 21 live Gumroad listings")
    require(len(set(live_gumroad)) == 21, "live Gumroad URLs must be unique")
    summary = books.get("summary", {})
    require(summary.get("live_pdf_titles") == 21, "summary live_pdf_titles mismatch")
    require(summary.get("live_paperback_titles") == 1, "summary live_paperback_titles mismatch")
    require(summary.get("coming_soon_titles") == 1, "summary coming_soon_titles mismatch")
    require(summary.get("kids_volumes") == 20, "summary kids_volumes mismatch")

    files = catalog.get("files", {})
    senior_file = files.get("senior_book_1_interior", {})
    kids_file = files.get("kids_book_1_interior", {})
    senior_sample = files.get("senior_free_sample_pdf", {})
    kids_sample = files.get("kids_free_sample_pdf", {})
    require(senior_file.get("pages") == 106, "senior PDF pages must be 106")
    require(senior_file.get("bytes") == 115603, "senior PDF bytes mismatch")
    require(senior_file.get("sha256") == SENIOR_PDF_SHA, "senior PDF sha256 mismatch")
    require(kids_file.get("pages") == 75, "kids PDF pages must be 75")
    require(kids_file.get("bytes") == 659249, "kids PDF bytes mismatch")
    require(kids_file.get("sha256") == KIDS_PDF_SHA, "kids PDF sha256 mismatch")
    require(senior_sample.get("pages") == 6, "senior sample pages must be 6")
    require(senior_sample.get("mazes") == [1, 23, 45], "senior sample mazes mismatch")
    require(senior_sample.get("bytes") == 15497, "senior sample bytes mismatch")
    require(senior_sample.get("sha256") == SENIOR_SAMPLE_SHA, "senior sample sha256 mismatch")
    require(senior_sample.get("url") == SENIOR_SAMPLE, "senior sample URL mismatch")
    require(kids_sample.get("pages") == 6, "kids sample pages must be 6")
    require(kids_sample.get("mazes") == [1, 30, 60], "kids sample mazes mismatch")
    require(kids_sample.get("bytes") == 91902, "kids sample bytes mismatch")
    require(kids_sample.get("sha256") == KIDS_SAMPLE_SHA, "kids sample sha256 mismatch")
    require(kids_sample.get("url") == KIDS_SAMPLE, "kids sample URL mismatch")
    for name, entry in (("senior", senior_file), ("kids", kids_file), ("senior_sample", senior_sample), ("kids_sample", kids_sample)):
        require(bool(SHA_RE.fullmatch(str(entry.get("sha256", "")))), f"{name} sha256 is not 64 lowercase hex chars")
        require(entry.get("hosted_in_this_repo") is False, f"{name} must not be hosted in this repo")

    gen = catalog.get("generator", {})
    require(gen.get("url") == GEN_PAGE, "generator URL mismatch")
    require(gen.get("account_required") is False, "generator account_required must be false")
    require(gen.get("email_required") is False, "generator email_required must be false")
    require(gen.get("runs_in_browser") is True, "generator runs_in_browser must be true")
    require(gen.get("paper_sizes") == ["US Letter", "A4"], "generator paper sizes mismatch")
    require(gen.get("deterministic") is True, "generator deterministic must be true")
    require(gen.get("output_pages") == 2, "generator output_pages must be 2")
    require([p.get("id") for p in gen.get("presets", [])] == ["senior-easy", "senior-medium", "kids-4-6", "kids-6-8"], "generator preset ids mismatch")
    require([(p.get("path_mm"), p.get("wall_pt")) for p in gen.get("presets", [])] == [(19, 3), (7, 2), (25, 4), (12, 3)], "generator preset sizes mismatch")
    require(gen.get("example_url", "").endswith("#senior-easy/letter/123"), "generator example URL mismatch")

    license_info = catalog.get("license", {})
    require(license_info.get("publisher") == "Big Path Puzzle Press", "license publisher mismatch")
    require(license_info.get("copyright_year") == 2026, "license copyright year mismatch")
    require(license_info.get("docs_license") == "MIT", "docs license must be MIT")
    require("do not resell" in license_info.get("product_license", "").lower(), "product license text missing resale limit")
    require("personal, classroom and care-home" in license_info.get("free_sample_use", ""), "sample use terms mismatch")
    require(bool(catalog.get("red_lines")), "red_lines must not be empty")
    verification = catalog.get("verification", {})
    require(verification.get("source_commit_short") == SOURCE_COMMIT, "verification commit mismatch")
    require(verification.get("snapshot_date") == SNAPSHOT_DATE, "verification date mismatch")
    require(verification.get("live_gumroad_titles") == 21, "verification live Gumroad titles mismatch")
    require(verification.get("live_sample_pdfs") == 2, "verification live sample PDFs mismatch")

    faq_entries = catalog.get("faq", [])
    require(len(faq_entries) >= 12, "expected at least 12 FAQ entries")
    for entry in faq_entries:
        require(bool(entry.get("question")) and bool(entry.get("answer")), "FAQ entry missing question or answer")
        require(len(entry.get("answer", "")) >= 80, f"FAQ answer too short: {entry.get('question')}")

    twin_entries = catalog.get("docs", {}).get("twins", [])
    require([entry.get("file") for entry in twin_entries] == list(TWINS), "catalog docs.twins must match the bundled Markdown twins in order")
    require(catalog.get("docs", {}).get("twins_count") == len(TWINS), "docs.twins_count mismatch")
    for entry in twin_entries:
        require(bool(entry.get("title")), f"missing twin title for {entry.get('file')}")
        require(bool(entry.get("purpose")), f"missing twin purpose for {entry.get('file')}")

    twin_texts: dict[str, str] = {}
    for name in TWINS:
        path = ROOT / name
        if not path.is_file():
            errors.append(f"missing twin {name}")
            continue
        text = path.read_text(encoding="utf-8")
        twin_texts[name] = text
        require(text.startswith("# Big Path Puzzle Press"), f"{name} must start with the press H1")
        require(len(text) >= 700, f"{name} is too short ({len(text)} chars)")
        require(len(re.findall(r"^# ", text, re.M)) == 1, f"{name} must have exactly one H1")
        require("## " in text, f"{name} needs H2 sections")
        require(SENIOR_GUMROAD in text, f"{name} must link the senior Gumroad listing")
        require(KIDS_GUMROAD in text, f"{name} must link the kids Gumroad listing")
        require(HUB in text, f"{name} must link the publisher hub")
        require(f"{RAW_BASE}/llms.txt" in text, f"{name} must link the agent index")
        require(f"Last verified: {SNAPSHOT_DATE}" in text, f"{name} must include the verification date")
        require(TWIN_FOOTER in text, f"{name} must include the snapshot footer")
        first_lines = [line for line in text.splitlines() if line.strip()][:10]
        require(any(line.startswith("> ") for line in first_lines), f"{name} needs an answer-first blockquote")

    overview = twin_texts.get("overview.md", "")
    for token in ("$4.99", "$9.99", "21 printable PDF", "Book 2", "B0HT59PLXP", "0.92", "0.60", "3.2 points"):
        require(token in overview, f"overview.md missing token: {token}")
    pricing_md = twin_texts.get("pricing.md", "")
    for token in ("$4.99", "$9.99", "$0.11", "$0.17", "not on sale", "no subscription", "Gumroad", "B0HT59PLXP"):
        require(token in pricing_md, f"pricing.md missing token: {token}")
    specs_md = twin_texts.get("print-specs.md", "")
    for token in ("106", "75", "0.92", "0.60", "0.44", "3.2", "page 95", "61", "6 pages", SENIOR_PDF_SHA, KIDS_PDF_SHA, SENIOR_SAMPLE_SHA, KIDS_SAMPLE_SHA):
        require(token in specs_md, f"print-specs.md missing token: {token}")
    catalog_md = twin_texts.get("book-catalog.md", "")
    for book in senior + kids:
        subtitle = book["subtitle"]
        if book in senior:
            subtitle = subtitle.split(": ", 1)[-1]
        require(subtitle in catalog_md, f"book-catalog.md missing subtitle for {book['id']}")
        if book.get("gumroad_url"):
            require(book["gumroad_url"] in catalog_md, f"book-catalog.md missing URL for {book['id']}")
    for token in ("B0HT59PLXP", "Coming soon, not on sale", "No checkout yet"):
        require(token in catalog_md, f"book-catalog.md missing token: {token}")
    samples_md = twin_texts.get("free-samples.md", "")
    for token in (SENIOR_SAMPLE, KIDS_SAMPLE, SENIOR_SAMPLE_SHA, KIDS_SAMPLE_SHA, "15,497", "91,902", "Maze 1", "Maze 23", "Maze 45", "Maze 30", "Maze 60"):
        require(token in samples_md, f"free-samples.md missing token: {token}")
    generator_md = twin_texts.get("maze-generator.md", "")
    for token in ("Senior Easy", "Senior Medium", "Kids 4-6", "Kids 6-8", "19 mm", "7 mm", "25 mm", "12 mm", "US Letter", "A4", "#senior-easy/letter/123"):
        require(token in generator_md, f"maze-generator.md missing token: {token}")
    quickstart_md = twin_texts.get("quickstart.md", "")
    for token in ("$4.99", "$9.99", "61 pages", "python3 -m unittest discover -s tests -v", "python3 scripts/verify.py --check", "no API", "B0HT59PLXP"):
        require(token in quickstart_md, f"quickstart.md missing token: {token}")
    license_md = twin_texts.get("license-and-use.md", "")
    for token in ("household or your own group", "do not resell or share the file", "personal, classroom and care-home", "MIT", "Big Path Puzzle Press", "does not grant rights"):
        require(token in license_md, f"license-and-use.md missing token: {token}")
    faq_md = twin_texts.get("faq.md", "")
    for entry in faq_entries:
        require(entry["question"] in faq_md, f"faq.md missing question: {entry['question']}")
        require(entry["answer"] in faq_md, f"faq.md missing answer for: {entry['question']}")

    llms_path = ROOT / "llms.txt"
    llms = llms_path.read_text(encoding="utf-8") if llms_path.is_file() else ""
    require(llms.startswith("# Big Path Puzzle Press Large Print Maze Books\n"), "llms.txt must start with the press H1")
    require("\n> " in llms, "llms.txt must have a blockquote summary")
    require("## Core docs" in llms and "## Key facts" in llms, "llms.txt missing required sections")
    for token in ("$4.99", "$9.99", "B0HT59PLXP", "not on sale"):
        require(token in llms, f"llms.txt missing token: {token}")
    require(SENIOR_GUMROAD in llms, "llms.txt missing senior Gumroad listing URL")
    require(KIDS_GUMROAD in llms, "llms.txt missing kids Gumroad listing URL")
    for name in TWINS:
        require(f"{RAW_BASE}/{name}" in llms, f"llms.txt does not index {name}")
    for target in ("llms-full.txt", "catalog.json", "README.md"):
        require(f"{RAW_BASE}/{target}" in llms, f"llms.txt does not link {target}")

    full_path = ROOT / "llms-full.txt"
    if not full_path.is_file():
        errors.append("missing llms-full.txt")
    else:
        full = full_path.read_text(encoding="utf-8")
        require(full == render_full(), "llms-full.txt is stale; run scripts/verify.py --write")
        for name, text in twin_texts.items():
            require(text.strip() in full, f"llms-full.txt is missing {name}")

    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8") if readme_path.is_file() else ""
    for target in ("llms.txt", "llms-full.txt", "catalog.json"):
        require(f"{RAW_BASE}/{target}" in readme, f"README.md missing link to {target}")
    for name in TWINS:
        require(f"{RAW_BASE}/{name}" in readme, f"README.md missing link to {name}")
    require(SENIOR_GUMROAD in readme, "README.md missing senior Gumroad URL")
    require(KIDS_GUMROAD in readme, "README.md missing kids Gumroad URL")
    require(SENIOR_SAMPLE in readme, "README.md missing senior sample URL")
    require(KIDS_SAMPLE in readme, "README.md missing kids sample URL")
    require("python3 -m unittest discover -s tests -v" in readme, "README.md missing test command")
    require("python3 scripts/verify.py --check" in readme, "README.md missing verify command")
    require("python3 scripts/verify.py --write" in readme, "README.md missing write command")
    require("coming soon" in readme, "README.md missing coming soon status")
    require("not needed" in readme and "Google" in readme, "README.md missing honest llms.txt scope note")

    gumroad_urls = _gumroad_urls(catalog)
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        rel = path.relative_to(ROOT).as_posix()
        if path.suffix == ".py":
            text = path.read_text(encoding="utf-8")
            for char, label in (("\u2014", "em dash"), ("\u2013", "en dash")):
                require(char not in text, f"{rel} contains an {label}")
            continue
        text = path.read_text(encoding="utf-8")
        for bad in FORBIDDEN_TEXT:
            require(bad not in text, f"{rel} contains forbidden text: {bad}")
        for char, label in (("\u2014", "em dash"), ("\u2013", "en dash")):
            require(char not in text, f"{rel} contains an {label}")
        for url in URL_RE.findall(text):
            clean = url.rstrip(".,;:")
            if not _is_allowed_external(clean, gumroad_urls):
                errors.append(f"{rel} has unapproved external URL: {clean}")
            base = clean.split("#", 1)[0].split("?", 1)[0]
            if base.startswith(RAW_BASE + "/"):
                target = base[len(RAW_BASE) + 1:]
                if not (ROOT / target).is_file():
                    errors.append(f"{rel} links a missing raw file: {target}")

    return errors


def validate() -> None:
    errors = collect_errors()
    if errors:
        print(f"FAILED with {len(errors)} error(s):", file=sys.stderr)
        for error in errors:
            print(f" - {error}", file=sys.stderr)
        raise SystemExit(1)
    catalog = load_catalog()
    print(
        "OK: "
        f"{len(TWINS)} Markdown twins, {len(catalog.get('books', {}).get('senior', [])) + len(catalog.get('books', {}).get('kids', []))} book rows, "
        f"llms.txt {len((ROOT / 'llms.txt').read_text(encoding='utf-8'))} chars, "
        f"llms-full.txt {len((ROOT / 'llms-full.txt').read_text(encoding='utf-8'))} chars."
    )


def write_full() -> None:
    content = render_full()
    (ROOT / "llms-full.txt").write_text(content, encoding="utf-8")
    print(f"Wrote llms-full.txt ({len(content)} chars)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the Big Path Puzzle Press large print maze books llms.txt bundle")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="validate committed files (default)")
    mode.add_argument("--write", action="store_true", help="rebuild llms-full.txt from the Markdown twins")
    args = parser.parse_args()
    if args.write:
        write_full()
        validate()
        return 0
    validate()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
