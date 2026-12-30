# Release v0.27.0 — the daily reads its sources

Release date: 2026-12-30

Until v0.26 the daily was written from link titles. It now opens each shortlisted page and writes only what the page supports.

## How a daily is written

1. Screening shortlists links, as before.
2. The runner reads up to 12 full pages and 5 short posts, following the article an HN or Bluesky post links to.
3. The model lists facts, each with a verbatim quote. Facts whose quote is not on the page, or whose number is not in the quote, are dropped.
4. The model writes from the remaining facts. Sentences that cite no fact, or add a number, are removed.

A report has at most five items, then "In brief" and "Seen, not read". Quiet days are short. Links covered in the last 14 days are not repeated.

## Evidence

- Replay of 2026-12-23 to 12-29, written by a substitute model: 30 random sentences checked by hand against the source, all traceable, none contradicted. One mistranslation, two omissions.
- One live run on 2026-12-30 with the production model: 12 sources read, 87 facts kept, 6 claims dropped, 3 items and 2 briefs, 6.8 minutes. The key figures in the three items matched their sources.

## Fixed

- Duplicate screening ids, gap lines that hid a covered direction, prompt markers in published lines, labels under the wrong section, and lost HN thread links. Details are in `CHANGELOG.md`.

## Watch after release

- **Cost.** The live run used 76k output tokens against about 30k before, which would be about $5 a month against the $4 budget. Extraction now asks for low reasoning effort; that saving has not been measured yet.
- **Omissions.** The checks catch invented claims, not missing ones.
- **Research log.** The daily no longer writes to `research-log.md`, field notes, the watchlist or the playbook.

To go back, set `EVIDENCE_DAILY: 'false'` in `cloud-agent.yml`. The old path is also the automatic fallback.
