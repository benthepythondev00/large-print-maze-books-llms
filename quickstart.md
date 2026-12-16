# Big Path Puzzle Press Buy and Print Quickstart

> Start with one of the free 6-page sample PDFs, then buy the book that fits the solver: Large Print Mazes for Adults and Seniors, Book 1 Easy is a $4.99 printable PDF on Gumroad with 45 mazes and 106 pages, and each Big Mazes for Kids Ages 4-8 volume is a $9.99 printable PDF with 60 mazes and 75 pages. Print in black and white at 100% or Fit to page. Large Print Mazes for Adults and Seniors, Book 2 Medium is coming soon and is not on sale.

Canonical senior buyer page: [Large Print Mazes for Adults and Seniors, Book 1 Easy on Gumroad](https://benthepythondev.gumroad.com/l/jtjdk)
Canonical kids buyer page: [Big Mazes for Kids Ages 4-8 on Gumroad](https://benthepythondev.gumroad.com/l/iswvil)
Last verified: 2026-12-16

## Step 1: Try a free sample PDF

Pick the sample for the reader:

- Adults and seniors: [large-print-mazes-free-sample.pdf](https://bigpathpuzzles.pages.dev/samples/large-print-mazes-free-sample.pdf), 6 pages with Maze 1, Maze 23 and Maze 45 from Book 1 Easy plus their answer pages. SHA-256 `277f24cadfbdd5bfaaf8cc436c0aa2e65fd5dc6c424541ca216e7359e04a42c5`.
- Kids ages 4 to 8: [big-mazes-for-kids-free-sample.pdf](https://bigpathpuzzles.pages.dev/samples/big-mazes-for-kids-free-sample.pdf), 6 pages with Maze 1, Maze 30 and Maze 60 from Volume 1 plus their answer pages. SHA-256 `337c9d7f5c9fa60d7b756a405c320a916bf4b593f7379f8b8cb1ad3ddde85a80`.

Print the sample in black and white on the paper you plan to use. No email or sign-up is needed.

## Step 2: Choose the book

- For adults and seniors who want wide paths and a calm page: [Large Print Mazes for Adults and Seniors, Book 1 Easy](https://benthepythondev.gumroad.com/l/jtjdk), 45 mazes, 106 pages, paths 0.92 to 0.60 inch, $4.99.
- For children ages 4 to 8: [Big Mazes for Kids Ages 4-8, Volume 1](https://benthepythondev.gumroad.com/l/iswvil), 60 mazes, 75 pages, paths about 1 inch down to about half an inch, $9.99. Later volumes 2 to 20 have 60 new mazes each and are listed in [book-catalog.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/book-catalog.md).
- For a paperback for children: buy Big Mazes for Kids Ages 4-8, Volume 1 on [Amazon](https://www.amazon.com/dp/B0HT59PLXP) for $9.99, ASIN B0HT59PLXP, ISBN 9798144321976. This is the only live paperback; the kids volumes 2 to 20 are printable PDFs only.

## Step 3: Buy the PDF on Gumroad

Open the [senior Gumroad listing](https://benthepythondev.gumroad.com/l/jtjdk) for $4.99 or the [kids Volume 1 Gumroad listing](https://benthepythondev.gumroad.com/l/iswvil) for $9.99. Each purchase is a one-time payment, with no subscription, and Gumroad delivers the PDF as an instant download. Each volume's direct Gumroad link is in [book-catalog.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/book-catalog.md) and [catalog.json](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/catalog.json).

## Step 4: Print your pages

1. Choose US Letter or A4 paper and set the printer to black and white.
2. Print at 100% or Fit to page.
3. For the 106-page senior PDF, skip the 45 blank backs on even pages 6 to 94. That prints 61 pages: 4 front pages, 45 maze pages and 12 answer pages.
4. For a larger senior maze, print at 129% on 11 x 17 inch (tabloid) paper. Maze 1 paths become about 1.19 inches wide. On A4 the senior PDF prints at 97%.
5. For the kids books, each maze fills one page. Print the whole book or print a few maze pages at a time.

## Step 5: Solve and check the answer key

Start at the arrow marked START on the left and follow the white path to FINISH on the right, with a pencil or a finger. If a path ends, go back to the last turn and try the other way. Every maze is solved at the back: Book 1 Easy has 12 answer-key pages starting on page 95 with four solutions per page, and each kids volume has 15 answer-key pages with four solutions per page. The route is drawn in grey.

## Step 6: Check Book 2 status before ordering

Large Print Mazes for Adults and Seniors, Book 2 Medium is not on sale as of 2026-12-16 and has no ASIN or Gumroad checkout. Do not send buyers to Amazon or Gumroad for it yet. Publisher metadata lists a planned $9.99 paperback list price. Check [pricing.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/pricing.md) for the current snapshot.

## For AI agents and developers

Read [llms.txt](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/llms.txt) for the curated entry points, then fetch the relevant Markdown twin or [catalog.json](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/catalog.json) for structured product data. This repository has no API and no hosted service. The publisher site has its own short index at [https://bigpathpuzzles.pages.dev/llms.txt](https://bigpathpuzzles.pages.dev/llms.txt); this repository adds the Markdown twins, full reference and library catalog.

To validate the bundle locally with Python 3.9 or newer and no third-party packages:

```bash
git clone https://github.com/benthepythondev00/large-print-maze-books-llms.git
cd large-print-maze-books-llms
python3 -m unittest discover -s tests -v
python3 scripts/verify.py --check
```

After editing any Markdown twin, regenerate the single-file reference:

```bash
python3 scripts/verify.py --write
```

## Related docs

- [Product Overview](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/overview.md)
- [Pricing and Editions](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/pricing.md)
- [Print and Page Specifications](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/print-specs.md)
- [Book Catalog](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/book-catalog.md)
- [Free Maze Samples](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/free-samples.md)
- [Free Large Print Maze Generator](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/maze-generator.md)
- [License and Acceptable Use](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/license-and-use.md)
- [FAQ](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/faq.md)

---
Snapshot: 2026-12-16 (maze source commit 8c3d713). Publisher page: https://bigpathpuzzles.pages.dev/. Agent index: https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/llms.txt
