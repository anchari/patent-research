# patent-research

> **Start here:** the supported entry point is the agent skill in [`skills/patent-search/`](skills/patent-search/). It is self-contained (scripts, report template and assets included); its [README](skills/patent-search/README.md) covers install and usage. `webapp/` is an incomplete earlier prototype, and `PRD.md` / `DESIGN.md` are development notes.

## Overview

This workflow generates a plain-English portfolio analysis for any company's patents in a given subject area — it discovers all matching US patents (including ones acquired via M&A), filters out false positives, and produces a categorized summary of what the company is actually inventing in the form of a narrative analysis doc. It's valuable for researchers, analysts, and investors who need to evaluate a company's IP strategy and technical focus areas without reading through dozens of patents written in dense legal language themselves.

## Problem it solves

Researching a company's patent portfolio in a given technology area is slow, manual work: you have to find every legal entity name the company has filed under (including acquired subsidiaries), search USPTO by assignee, weed out irrelevant results that title-keyword searches inevitably drag in, read dense legal-language abstracts to figure out what each patent actually does, and then synthesize all of that into something a human can use for competitive/technical analysis. This repo automates the mechanical/slow parts and pairs them with an LLM for the parts that need judgment.

It's a hybrid Python scripts + Claude Code skill workflow (`/patent-search [company] | [subject]`) — see the full step-by-step breakdown below. One example report is committed: Waymo LLC's vehicular wireless communications portfolio (29 issued patents and 5 pending applications, 2015–2025), compared against Tesla, as Markdown and HTML.

See `PRD.md` for use cases, requirements and the roadmap (including backlog and future ideas), and `DESIGN.md` for the full system design, data sources and known limitations (e.g., the 404-as-empty-result quirk in the USPTO API, fragility of Google Patents scraping).

## How it works

The workflow is driven by a **Claude Code skill** (`/patent-search`) that handles all the judgment-intensive steps interactively. The Python scripts in this repo handle the slow data-fetch steps that the skill orchestrates. Neither the scripts alone nor the skill alone is the complete workflow — they work together.

### Full workflow

```
1. Company disambiguation    [Claude]   Query USPTO to find all legal entity names for the
                                        company. Confirm with user which to include.

2. Keyword generation        [Claude]   Propose short title keywords (USPTO search) and
                                        fuller relevance concepts (abstract review).
                                        Confirm with user before searching.

3. Patent discovery          [Script]   fetch_patents.py queries USPTO ODP API by assignee
                                        name (+ optional title keywords for large filers).
                                        Returns candidate application numbers.

4. Metadata fetch            [Script]   fetch_metadata.py retrieves title, inventors, patent
                                        number, grant date, and status for each application.

5. Abstract fetch            [Script]   fetch_abstracts.py scrapes Google Patents for the
                                        abstract of each candidate patent.

6. Relevance filter          [Claude]   Read each abstract. Discard patents that don't
                                        genuinely relate to the subject area. Title keywords
                                        produce false positives — the abstract is the
                                        authoritative relevance gate.

7. Summarization             [Claude]   Write a 2–3 sentence plain-English summary per
                                        retained patent.

8. Categorization            [Claude]   Review all patents holistically. Create 5–12 logical
                                        categories and assign each patent to 1–2.

9. CSV export                [Claude]   Write [company]-[subject]-patents.csv to the current
                                        working directory.

10. Narrative report         [Claude]   Write [company]-[subject]-report.md covering:
                                        innovation areas, partner-reliance gaps, key
                                        inventor profiles, and a patent-reference appendix.
```

### Prerequisites

- **An agent that supports Agent Skills (`SKILL.md`)** and can run shell commands and write files: built and tested with Claude Code; untested with OpenAI Codex and Gemini CLI. The skill folder `skills/patent-search/` is self-contained, so copy it (or symlink it, to pick up edits to this repo) into your agent's skills folder:
  ```bash
  # Claude Code
  cp -R skills/patent-search ~/.claude/skills/
  # Codex or Gemini CLI (both read ~/.agents/skills)
  mkdir -p ~/.agents/skills && cp -R skills/patent-search ~/.agents/skills/
  ```
- **USPTO ODP API key** — free, get one at [data.uspto.gov](https://data.uspto.gov/apis/getting-started). Export it as `USPTO_API_KEY` in your shell profile, or put `USPTO_API_KEY=...` in a `.env` file in the directory you run the agent from (copy `.env.example`; `.env` is gitignored). The scripts check the environment first, then `./.env`.
- **Python 3.9+** for the fetch scripts (standard library only, nothing to install)

### Running the workflow

In Claude Code, run:
```
/patent-search [company name] | [subject area] | [optional competitors, comma-separated]
```

In other agents, ask in plain language, for example "Use the patent-search skill to analyze Waymo LLC's wireless communications patents".

Examples:
```
/patent-search Waymo LLC | wireless communications
/patent-search Apple Inc | noise cancellation
/patent-search 3M Company | battery technology
/patent-search Example Robotics Inc | full portfolio | Rival Robotics Inc, Other Robotics Corp
```

If `USPTO_API_KEY` isn't set, the skill asks for a key first. It then walks through company disambiguation and keyword confirmation before invoking the scripts.

### Web app (alternative to Claude Code) — incomplete

> The web app runs an earlier version of the workflow and is **not functionally equivalent** to the `/patent-search` skill (no competitor comparison, status labels, coverage section, filing chart or claim analysis). Use the skill for complete reports. See `webapp/PRD.md` ("Future direction").

An earlier version of the interactive workflow — company/keyword approval, live progress, categorization review — is also available as a local web app in `webapp/`, for running it without a Claude Code session open. It's a second interface on top of the same scripts and USPTO/Anthropic APIs; the CLI scripts and `/patent-search` skill above are unaffected either way. See `webapp/PRD.md` and `webapp/DESIGN.md` for what it does and how it's built, or jump straight to setup:

```bash
cd webapp
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --app-dir backend --reload --port 8000
# open http://localhost:8000
```

Reads `USPTO_API_KEY` and `ANTHROPIC_API_KEY` from a `.env` file at the repo root.

---

## Scripts

The three fetch scripts are the data-fetch layer. They live in `skills/patent-search/scripts/` and use only the Python standard library. They are called by the skill but can also be run manually to re-fetch data without re-running the full interactive workflow. Each reads the API key from `$USPTO_API_KEY`, then from `.env` in the working directory (passing it as the last positional argument still works, but exposes it in shell history). The examples below run from the repo root with `S=skills/patent-search/scripts`.

When the skill runs, it writes its intermediate files to `.patent-search/[company]-[subject]/` (gitignored), not the repo root. Any `*.txt` or `*.json` files from running the scripts by hand are gitignored too. Only the final outputs in `data/` are committed.

### fetch_patents.py

Queries the USPTO ODP API for all applications where the given name appears as an assignee. Uses the `assignmentBag` field, which covers original filings and patents reassigned after filing (e.g., through acquisition).

```bash
# Small filer — fetch everything (hard cap: 500 results)
python3 $S/fetch_patents.py "Tropos Networks, Inc." --output tropos_app_numbers.txt

# Large filer — filter by title keywords to stay under the cap
python3 $S/fetch_patents.py "Apple Inc" \
  --keywords "noise cancellation" "audio processing" "microphone" \
  --output apple_audio_app_numbers.txt
```

**Hard cap:** exits with an error if the query matches more than 500 results. Use `--keywords` to narrow by invention title for large filers. Single-word keywords match as prefixes (`antenna` matches `antennas`); multi-word keywords match as exact phrases within the title, so keep them short (1–3 words).

### fetch_metadata.py

Fetches structured metadata for each application number from the USPTO `/meta-data` endpoint.

```bash
python3 $S/fetch_metadata.py tropos_app_numbers.txt --output tropos_metadata.json
```

Output fields per application: `patentNumber`, `inventionTitle`, `applicationStatusDescriptionText`, `grantDate`, `filingDate`, `inventorBag`, `assignmentBag`.

### fetch_abstracts.py

Scrapes Google Patents for the abstract of each issued patent in the metadata file.

```bash
python3 $S/fetch_abstracts.py tropos_metadata.json --output tropos_abstracts.json
```

Uses a 0.8s delay between requests to avoid rate limiting. Tries both `B2` and `B1` URL suffixes on 404.

### odp_client.py

Shared helper that every USPTO ODP request goes through (both scripts above and the web app). It enforces ODP's rate limits machine-wide: one request in flight at a time, at least 0.3s between requests, and automatic retry with backoff on HTTP 429. The limits are fixed and can't be overridden. `fetch_metadata.py --delay` adds extra time on top. For ad hoc ODP calls in Python, add the scripts folder to `sys.path` and use `from odp_client import get_api_key, odp_get_json`.

---

## Data files

Output files are stored in `data/`. Each run produces three files with the same base name:
- `[company-slug]-[subject-slug]-patents.csv` — structured data (number, title, category, summary, inventors, year, status, filed, total_claims, independent_claims, shortest_independent_words, claim_breadth; claim columns are filled for issued patents only). `status` is "Issued" or "Published Application (Pending)" ("Published Application (Abandoned)" only on request)
- `[company-slug]-[subject-slug]-report.md` — narrative analysis (short headline, innovation areas, gaps, optional competitive comparison, key inventor profiles, summary, patent-reference appendix, and a portfolio-details appendix with the filing-activity chart, origin, experimental portfolio strength and coverage of issued patents vs. pending applications)
- `[company-slug]-[subject-slug]-competitors-patents.csv` — only when competitors are given: competitor filings mapped to the same categories (at most 3 competitors, 100 filings each)

Coverage limits: the USPTO data only shows issued patents and published applications. Unpublished nonprovisionals (roughly the last 18 months of filings), provisional applications and foreign filings are not visible, so each report includes a coverage section (in its portfolio-details appendix) and, where available, reconciles counts against the company's 10-K or S-1 disclosure.
- `[company-slug]-[subject-slug]-report.html` — same report as a self-contained HTML file

| File | Description |
|---|---|
| `data/waymo-llc-wireless-communications-v2-report.md` | Example report: Waymo's vehicular wireless communications portfolio, compared against Tesla (also as `.html`). The run's CSVs aren't published. |

## License

MIT, Copyright (c) 2026 Narasimha Chari. Source: https://github.com/anchari/patent-research. See [LICENSE](LICENSE). If you copy or redistribute the skill, keep the copyright notice and the LICENSE file with it.
