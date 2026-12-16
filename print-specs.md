# Big Path Puzzle Press Large Print Maze Books Print and Page Specifications

> Every Big Path Puzzle Press maze book is US Letter, 8.5 x 11 inches, with black vector lines on white paper, one maze per page, and every maze solved in the answer key at the back. Large Print Mazes for Adults and Seniors, Book 1 Easy is 106 pages with 45 mazes on right-hand pages 5 to 93, blank backs on pages 6 to 94, paths from 0.92 to 0.60 inch and 3.2 point walls. Each Big Mazes for Kids Ages 4-8 volume is 75 pages with 60 mazes and 15 answer pages.

Canonical senior buyer page: [Large Print Mazes for Adults and Seniors, Book 1 Easy on Gumroad](https://benthepythondev.gumroad.com/l/jtjdk)
Canonical kids buyer page: [Big Mazes for Kids Ages 4-8 on Gumroad](https://benthepythondev.gumroad.com/l/iswvil)
Last verified: 2026-12-16

## Common print properties

| Property | Value |
| --- | --- |
| Trim size | 8.5 x 11 inches (US Letter, 612 x 792 points) |
| Ink | Black only on white paper |
| Art | Vector lines, no raster images, no gray shading |
| Maze layout | One maze per page, START arrow on the left, FINISH arrow on the right |
| Answer keys | Every maze solved, four solutions to a page, route drawn in grey |
| Enlargement | Vector PDFs scale cleanly; A4 prints at 97% and 11 x 17 inch tabloid prints at 129% |

## Senior line page map

Large Print Mazes for Adults and Seniors, Book 1 Easy has 106 pages:

| Pages | Role |
| --- | --- |
| 1 to 4 | Front matter, including the 16 point start guide on page 3 with a carer or helper section, and the About this book page on page 4 |
| 5 to 93, odd pages | 45 mazes, one per right-hand page |
| 6 to 94, even pages | Blank backs behind each maze |
| 95 to 106 | 12 answer-key pages, four solved mazes per page, all 45 mazes covered |

Maze page N is on page 5 + 2(N - 1) for mazes 1 to 45. To print the 45 maze pages at home, skip the 45 blank backs on even pages 6 to 94, which leaves 61 pages to print. Maze numbers are set in 26 point type. The start guide and About page are set in 16 point type.

| Spec | Book 1 Easy | Book 2 Medium (coming soon, not on sale) |
| --- | --- | --- |
| Mazes | 45 | 45 |
| Pages | 106 | 106 |
| Columns, first to last maze | 6 to 9 cells | 9 to 12 cells |
| Path width, first to last maze | 0.92 to 0.60 inch | 0.60 to 0.44 inch |
| Wall weight | 3.2 points | 3.2 points |
| Dead ends | 46 in the first 15 mazes, about 3 a maze; more after that | Every maze keeps its dead ends |
| Seed | 6145 | 8317 |
| Answer pages | 12, starting page 95 | 12, designed at the back |

Book 2 Medium has no ASIN or checkout and is not on sale as of 2026-12-16. No health, memory or dementia claims appear in either book.

## Kids line page map

Each Big Mazes for Kids Ages 4-8 volume has 75 pages: 60 maze pages, one per page, followed by 15 answer-key pages with four solved mazes per page. Volume 1 starts at 6 x 8 cells on Maze 1, with paths about 1 inch wide, and ends at 12 x 15 cells on Maze 60, with paths about half an inch wide. Volumes 2 to 20 use the same 75-page format, 60 mazes per volume, their own seeds and subtitles, and grids that step from 6 x 8 to 12 x 15 cells. Every maze has START and FINISH arrows and a solution in the grey-route answer key.

## Printing at home

1. Print in black and white at 100% or Fit to page on US Letter or A4.
2. For an even larger senior maze, print at 129% on 11 x 17 inch (tabloid) paper. Maze 1 of Book 1 Easy then has paths about 1.19 inches wide.
3. For the 106-page senior PDF, skip the 45 blank backs on even pages 6 to 94 to print only the 61 pages that carry a maze, a guide or an answer.
4. Print page 1 of the free generator PDF only if you want to keep the answer hidden.

## File fingerprints

The paid PDFs are delivered by Gumroad and Amazon and are not hosted in this repository. These fingerprints identify the source files from commit 8c3d713.

| File | Pages | Bytes | SHA-256 | Source |
| --- | --- | --- | --- | --- |
| Senior Book 1 interior and paid PDF | 106 | 115,603 | `6c0017fad82f6453a31f72a8e75ebc3f5bec422182249c0be11f2dc0144538a8` | Source project senior/book/interior.pdf |
| Kids Volume 1 interior | 75 | 659,249 | `3b9dc498be550e64c81db322604b3ceaae82c59bb58d365a930eb031ef3b961e` | Source project book/interior.pdf |
| Senior free sample PDF | 6 | 15,497 | `277f24cadfbdd5bfaaf8cc436c0aa2e65fd5dc6c424541ca216e7359e04a42c5` | Live 2026-12-16, HTTP 200 |
| Kids free sample PDF | 6 | 91,902 | `337c9d7f5c9fa60d7b756a405c320a916bf4b593f7379f8b8cb1ad3ddde85a80` | Live 2026-12-16, HTTP 200 |

Each free sample matches the publisher site copy byte for byte. The source tests re-solve every sample maze from START to FINISH and check that each sample page is the book's own page.

## Related docs

- [Product Overview](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/overview.md)
- [Book Catalog](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/book-catalog.md)
- [Free Maze Samples](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/free-samples.md)
- [Buy and Print Quickstart](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/quickstart.md)
- [FAQ](https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/faq.md)

---
Snapshot: 2026-12-16 (maze source commit 8c3d713). Publisher page: https://bigpathpuzzles.pages.dev/. Agent index: https://raw.githubusercontent.com/benthepythondev00/large-print-maze-books-llms/main/llms.txt
