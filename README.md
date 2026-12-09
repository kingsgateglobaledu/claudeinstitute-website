# Claude Institute website: build source

Python scripts that generate the static site on the `main` branch.

Setup (paths are fixed in the scripts):
- this branch -> /home/claude/build
- `main` branch -> /home/claude/site (the built site)

Build: `python3 /home/claude/build/build.py` (writes HTML, sitemap.xml and cache-busted asset links into /home/claude/site).
Blog articles live in `content_data.py` (BLOG list). Each article: path, nav, title (<=65 chars), desc (110-160 chars), h1, answer, sections, faq, related.
