# Pearson Edexcel A-level Politics (9PL0) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated — never edit it by hand.

## Rebuild

```
python tools/fetch_edexcel.py                # papers 01/02/3A/3B, mark schemes, reports (June 2019 – June 2025)
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
```

Preview: the `edxpol-site` launch configuration (port 8803).

## What is where

- `bank/topics.py` – 6 sections, 28 topics: UK Politics, core ideas, UK Government, optional ideas, USA (3A), Global Politics (3B).
- `bank/q_politics.py` – essay questions (source 30, essay 30, ideas 24, examine 12, analyse 12) with Pearson-style levels and AO content.
- `bank/notes_politics.py` – notes with the specification's key thinkers, quick checks.
- `gen/mocks.py` – every question EITHER/OR as Pearson prints them; Paper 2 prints all five optional ideas; Paper 3 for both routes.

Real Pearson papers, mark schemes and reports are © Pearson and linked for private revision; everything else is original.
