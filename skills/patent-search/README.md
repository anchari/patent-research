# patent-search

An agent skill (built for Claude Code; adaptable to Codex, Gemini CLI and other agents that read `SKILL.md`) that analyzes a company's US patents and published patent applications in a subject area. It summarizes each filing in plain English, groups them into categories, and writes a CSV plus a narrative report in Markdown and HTML, optionally compared against up to 3 competitors.

The folder is self-contained: the Python fetch scripts, report template and HTML annotation assets all ship inside it, so it works when copied or unzipped into any agent's skills folder.

```
patent-search/
├── SKILL.md                     Workflow instructions (Steps 1–9)
├── scripts/                     Python 3.9+, standard library only
│   ├── fetch_patents.py         Assignee (+ title keyword) search → application numbers
│   ├── fetch_metadata.py        Application numbers → metadata JSON
│   ├── fetch_abstracts.py       Metadata JSON → abstracts from Google Patents
│   └── odp_client.py            Rate-limited USPTO ODP client, API key lookup
├── LICENSE                      MIT license
├── references/report-format.md  CSV columns and report template (loaded at Steps 7–8)
└── assets/                      annotate.css / annotate.js for the HTML report
```

## Requirements

- An agent that can run shell commands, make network requests (api.uspto.gov, patents.google.com) and write files to the working directory. Web search is optional; it's used for inventor LinkedIn lookups and 10-K/S-1 patent counts.
- Python 3.9 or later. No packages to install.
- A free **USPTO Open Data Portal (ODP) API key** from [data.uspto.gov](https://data.uspto.gov/apis/getting-started), in the `USPTO_API_KEY` environment variable or in a `.env` file (`USPTO_API_KEY=...`) in the directory you run the agent from. If neither is set, the skill asks for one.

## Install

Copy or symlink this folder into your agent's skills folder:

```bash
# Claude Code
cp -R skills/patent-search ~/.claude/skills/
# Codex or Gemini CLI (both read ~/.agents/skills)
mkdir -p ~/.agents/skills && cp -R skills/patent-search ~/.agents/skills/
```

Use `ln -s` instead of `cp -R` if you want edits in this repo to take effect without reinstalling.

## Usage

In Claude Code:

```
/patent-search [company name] | [subject area] | [optional: up to 3 competitors, comma-separated]
```

```
/patent-search Meta Platforms | augmented reality
/patent-search 3M Company | noise cancellation
/patent-search Example Robotics Inc | full portfolio | Rival Robotics Inc, Other Robotics Corp
```

In any agent, plain language works too, e.g. "Analyze Meta Platforms' augmented reality patents" or "Do a competitor patent landscape for Waymo's wireless communications patents against Tesla".

## What it does

1. **Finds the right legal entities**: queries USPTO for every assignee name matching the company (e.g., both "Facebook Inc" and "Meta Platforms Inc"), and asks you to confirm which to include
2. **Proposes search terms**: short title keywords for the USPTO search and fuller relevance concepts for the abstract review, for your approval
3. **Retrieves candidates**: every application assigned to the confirmed entities, narrowed by title keywords for large filers
4. **Fetches details**: metadata from USPTO, abstracts and claims from Google Patents; filters by reading each abstract and classifies status
5. **Summarizes** each retained filing in 2–3 plain-English sentences
6. **Categorizes** the portfolio into 5–12 themes
7. **Writes the CSVs**
8. **Writes the narrative report** (Markdown and annotatable HTML)
9. **Reports back** with counts, categories, the filing trend and the headline finding

## Outputs

The CSVs and reports are written to the current working directory. Intermediate files (search results, metadata, abstracts, claims) go in `.patent-search/[company]-[subject]/` under it, so they don't clutter the folder; delete that folder whenever you like, at the cost of re-fetching if you want to rebuild a report.

| File | Contents |
|---|---|
| `[company]-[subject]-patents.csv` | One row per retained filing (columns below) |
| `[company]-[subject]-competitors-patents.csv` | Only with competitors: `company`, `number`, `title`, `category`, `inventors`, `year`, `status`, `filed` |
| `[company]-[subject]-report.md` | Narrative report: headline, where the company is and isn't innovating, competitive comparison, key inventors, summary, patent reference appendix, portfolio-details appendix (filing activity, origin, experimental claim-strength rating, coverage) |
| `[company]-[subject]-report.html` | The same report, self-contained, with highlight-and-comment annotations saved to a sidecar `.annotations.json` |

Main CSV columns:

| Column | Description |
|---|---|
| `number` | Patent or application number (e.g., US10123456B2) |
| `title` | Official title |
| `category` | 1–2 category labels, semicolon-separated |
| `summary` | 2–3 sentence plain-English summary |
| `inventors` | Inventor names, comma-separated |
| `year` | Grant year (issued) or publication year (applications) |
| `status` | "Issued" or "Published Application (Pending)"; "Published Application (Abandoned)" only on request |
| `filed` | U.S. filing date, YYYY-MM-DD |
| `total_claims` | Claims as issued (issued patents only) |
| `independent_claims` | Independent claims (issued patents only) |
| `shortest_independent_words` | Word count of the shortest independent claim (issued patents only) |
| `claim_breadth` | "Broad", "Moderate" or "Narrow" (issued patents only; experimental) |

## Limits

- **500 raw results per search**: `fetch_patents.py` stops if an assignee query matches more than 500 USPTO records. Add title keywords to narrow it.
- **100 filings per company**: after deduplication, the skill keeps a working list of at most 100 filings for the company and for each competitor. For prolific filers in a broad area, narrow the subject or run several focused searches.
- **3 competitors** at most.
- **Visibility**: USPTO data shows issued patents and published applications only. Unpublished applications (roughly the last 18 months of filings), provisionals and foreign filings are invisible, so recent activity is under-counted; every report says so in its coverage section.
- USPTO requests are serialized machine-wide and spaced at least 0.3s apart, with backoff on HTTP 429. These limits can't be overridden.

## Tips

- **Use the legal name, not the brand**: "Meta Platforms Inc", not "Meta". The entity discovery step helps surface the right names.
- **Be specific with the subject area**: "wireless mesh networking" works better than "networking".
- **Renamed and acquired companies**: patents stay under the original assignee name after a rename or acquisition. Include the old and acquired entity names at the confirmation step.

## Running the scripts directly

The scripts can be run without the agent to re-fetch data. They read `USPTO_API_KEY` from the environment or `./.env`.

```bash
S=~/.claude/skills/patent-search/scripts
python3 $S/fetch_patents.py "Apple Inc" --keywords "noise cancellation" microphone --output apple_app_numbers.txt
python3 $S/fetch_metadata.py apple_app_numbers.txt --output apple_metadata.json
python3 $S/fetch_abstracts.py apple_metadata.json --output apple_abstracts.json
```

Single-word keywords match as prefixes (`antenna` matches `antennas`); multi-word keywords match as exact phrases in the title, so keep them to 1–3 words.

## License

MIT, Copyright (c) 2026 Narasimha Chari. Source: https://github.com/anchari/patent-research. See [LICENSE](LICENSE). If you copy or redistribute the skill, keep the copyright notice and the LICENSE file with it.
