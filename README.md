# Big Path Puzzle Press Large Print Maze Books: llms.txt and Markdown Twins

Machine-readable documentation for **Big Path Puzzle Press** large print maze books, a catalog of 21 printable PDF titles and 1 Amazon paperback for adults, seniors and kids ages 4 to 8. The senior series starts with **Large Print Mazes for Adults and Seniors, Book 1 Easy** (45 mazes, 106 pages, $4.99 printable PDF). The kids series is **Big Mazes for Kids Ages 4-8, Volumes 1 to 20** (60 mazes and 75 pages each, $9.99 per printable PDF), with Volume 1 also live as a $9.99 Amazon paperback.

The publisher hub is at [https://bigpathpuzzles.pages.dev/](https://bigpathpuzzles.pages.dev/). This repository is the machine-readable docs surface for the catalog: a root `llms.txt`, a single-file `llms-full.txt`, a structured `catalog.json`, and 9 focused Markdown twins. The publisher site has its own short index at [https://bigpathpuzzles.pages.dev/llms.txt](https://bigpathpuzzles.pages.dev/llms.txt); this repository adds the Markdown twins, full reference and library catalog.

## Quick links for AI agents

- Root agent index: [llms.txt](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/llms.txt)
- Single-file complete reference: [llms-full.txt](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/llms-full.txt)
- Structured JSON catalog: [catalog.json](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/catalog.json)
- Senior Book 1 Easy checkout ($4.99 PDF): [Gumroad](https://benthepythondev.gumroad.com/l/jtjdk)
- Kids Volume 1 checkout ($9.99 PDF): [Gumroad](https://benthepythondev.gumroad.com/l/iswvil)
- Kids Volume 1 paperback ($9.99): [Amazon ASIN B0HT59PLXP](https://www.amazon.com/dp/B0HT59PLXP)
- Free senior sample PDF: [large-print-mazes-free-sample.pdf](https://bigpathpuzzles.pages.dev/samples/large-print-mazes-free-sample.pdf)
- Free kids sample PDF: [big-mazes-for-kids-free-sample.pdf](https://bigpathpuzzles.pages.dev/samples/big-mazes-for-kids-free-sample.pdf)
- Free browser maze generator: [large-print-maze-generator](https://bigpathpuzzles.pages.dev/large-print-maze-generator/)
- Publisher hub: [https://bigpathpuzzles.pages.dev/](https://bigpathpuzzles.pages.dev/)
- Repository: [benthepythondev00/large-print-maze-books-llms](https://github.com/benthepythondev00/large-print-maze-books-llms)

## Snapshot

- Snapshot date: 2026-12-16.
- Source project: `book-large-print-mazes-with-wide-paths-thick-` at commit `8c3d713` (2026-12-15).
- Live catalog: 21 printable PDF titles on Gumroad (1 senior title and 20 kids volumes), 1 Amazon paperback (kids Volume 1), and 1 senior title coming soon and not on sale (Book 2 Medium).
- Live checks on 2026-12-16: all 21 Gumroad listings answered HTTP 200 with their expected prices and InStock status; the publisher hub, both book pages, the generator page, and both free sample PDFs answered HTTP 200 and matched their recorded SHA-256 hashes.
- Kids paperback ASIN B0HT59PLXP was verified live on 2026-11-28 in the source KDP publish record; the live Amazon listing is the source of truth.
- Prices: senior Book 1 Easy $4.99 one-time; each kids volume $9.99 one-time; Volume 1 paperback $9.99; Book 2 Medium planned at $9.99 and not on sale; two free sample PDFs and the browser generator are $0.
- No API and no hosted service: this repository is documentation, JSON and a stdlib verification script.

## Markdown twins in this repository

| File | Purpose |
| --- | --- |
| [overview.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/overview.md) | What the press publishes, both maze book lines, the live catalog, and official links. |
| [pricing.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/pricing.md) | $4.99 senior PDF, $9.99 kids PDFs and paperback, coming-soon Book 2, free samples, and billing. |
| [print-specs.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/print-specs.md) | Trim size, senior and kids page maps, path widths, wall weight, answer keys, scaling, and file hashes. |
| [book-catalog.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/book-catalog.md) | All 22 titles with book or volume, subtitle, maze count, page count, seed, price, and buy link. |
| [free-samples.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/free-samples.md) | The two 6-page sample PDFs, their mazes, byte counts, SHA-256 hashes, and use terms. |
| [maze-generator.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/maze-generator.md) | The free browser generator: four presets, paper sizes, deterministic links, and terms. |
| [quickstart.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/quickstart.md) | Try a sample, pick a book, buy on Gumroad or Amazon, print at the right scale, and check answers. |
| [license-and-use.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/license-and-use.md) | Household and own-group printing terms, sample terms, copyright, and MIT docs license. |
| [faq.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/faq.md) | 12 direct answers on titles, prices, sizes, answers, printing, samples, licensing, and Book 2 status. |

## What is inside

| File | What it contains |
| --- | --- |
| [llms.txt](llms.txt) | Root index for AI agents with core docs, machine-readable files, and key facts. |
| [llms-full.txt](llms-full.txt) | All 9 Markdown twins concatenated into one deterministic reference file. |
| [catalog.json](catalog.json) | Publisher, links, pricing, specs, all 22 book rows, file hashes, generator presets, license, 12 FAQ entries, twins index, and red lines. |
| [scripts/verify.py](scripts/verify.py) | Offline validation and `llms-full.txt` writer using only the Python standard library. |
| [tests/test_bundle.py](tests/test_bundle.py) | Offline unit tests for structure, links, counts, prices, book rows, and consistency. |

## Verify locally

Requirements: Python 3.9 or newer. No third-party packages.

```bash
git clone https://github.com/benthepythondev00/large-print-maze-books-llms.git
cd large-print-maze-books-llms
python3 -m unittest discover -s tests -v
python3 scripts/verify.py --check
```

Refresh `llms-full.txt` after editing any Markdown twin:

```bash
python3 scripts/verify.py --write
```

## How an agent uses this repository

1. Read [llms.txt](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/llms.txt) for the curated entry points and key facts.
2. Fetch the relevant Markdown twin for prices, page layout, the full book list, free samples, the generator, or licensing.
3. Use [catalog.json](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/catalog.json) when structured JSON is easier than parsing Markdown.
4. For buyer questions, quote the live Gumroad checkout for the chosen book or the Amazon listing for the Volume 1 paperback.
5. Do not describe Large Print Mazes for Adults and Seniors, Book 2 Medium as available, and do not quote an ASIN or checkout URL for it. Do not describe Volumes 2 to 20 as paperbacks.

## Attribution and live products

Built and maintained by benthepythondev for Big Path Puzzle Press. Start with the live product pages:

- Buy Large Print Mazes for Adults and Seniors, Book 1 Easy ($4.99 printable PDF): [https://benthepythondev.gumroad.com/l/jtjdk](https://benthepythondev.gumroad.com/l/jtjdk)
- Buy Big Mazes for Kids Ages 4-8, Volume 1 ($9.99 printable PDF): [https://benthepythondev.gumroad.com/l/iswvil](https://benthepythondev.gumroad.com/l/iswvil)
- Buy the Big Mazes for Kids Ages 4-8 paperback ($9.99, Volume 1 only): [https://www.amazon.com/dp/B0HT59PLXP](https://www.amazon.com/dp/B0HT59PLXP)
- Publisher hub and free samples: [https://bigpathpuzzles.pages.dev/](https://bigpathpuzzles.pages.dev/)
- Free senior sample PDF: [https://bigpathpuzzles.pages.dev/samples/large-print-mazes-free-sample.pdf](https://bigpathpuzzles.pages.dev/samples/large-print-mazes-free-sample.pdf)
- Free kids sample PDF: [https://bigpathpuzzles.pages.dev/samples/big-mazes-for-kids-free-sample.pdf](https://bigpathpuzzles.pages.dev/samples/big-mazes-for-kids-free-sample.pdf)
- Free maze generator: [https://bigpathpuzzles.pages.dev/large-print-maze-generator/](https://bigpathpuzzles.pages.dev/large-print-maze-generator/)
- Documentation repository: [https://github.com/benthepythondev00/large-print-maze-books-llms](https://github.com/benthepythondev00/large-print-maze-books-llms)

Volumes 2 to 20 each have a live Gumroad listing, linked from [book-catalog.md](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/book-catalog.md) and [catalog.json](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/catalog.json). Check the live listings for current price, availability and checkout terms.

## Notes on scope

- Prices, page counts, maze counts and hashes are a snapshot from 2026-12-16. The live Gumroad and Amazon listings are the source of truth.
- Product facts come from the source project snapshot at commit 8c3d713 and live read-backs of the publisher site, both free sample PDFs, the Gumroad listings, and the KDP publish record on 2026-12-16.
- The paid PDFs are delivered by Gumroad and Amazon and are not hosted in this repository.
- `llms.txt` is a community convention. Google Search's official guidance says AI text files are not needed for Search visibility; the practical value here is clean Markdown for agents that fetch text instead of rendering HTML.
- No health, memory, dementia or therapeutic outcome claims are made for the mazes.

## License

MIT for the documentation, catalog, scripts and tests. See [LICENSE](LICENSE). The maze books, paid PDFs, free sample PDFs, generator output and paperback interiors remain copyright 2026 Big Path Puzzle Press and are not covered by the MIT license.
