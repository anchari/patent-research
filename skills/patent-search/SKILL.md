---
name: patent-search
description: Analyze a company's US patent portfolio in a subject area from USPTO records. Finds the company's issued patents and published applications (including acquired entities), filters them by relevance, summarizes and categorizes each one, and writes a CSV plus a narrative report (Markdown and HTML), optionally compared against up to 3 competitors. Use for patent portfolio analysis, a competitor patent landscape, a USPTO patent search by company or assignee, "what is [company] patenting in [area]", or evaluating a company's IP or technical focus.
compatibility: Needs shell execution (runs bundled Python 3.9+ scripts, standard library only), network access to api.uspto.gov and patents.google.com, file write access to the working directory, and a free USPTO ODP API key in USPTO_API_KEY. Web search is optional (inventor lookups, 10-K figures).
license: MIT. Copyright (c) 2026 Narasimha Chari. Full text in LICENSE.
metadata:
  author: Narasimha Chari
  source: https://github.com/anchari/patent-research
argument-hint: "[company name] | [subject area] | [optional: competitor 1, competitor 2, competitor 3]"
---

The user wants to research the patent portfolio for a specific company and subject area:

$ARGUMENTS

If the line above is empty or still reads literally as a `$ARGUMENTS` placeholder (agents that don't substitute arguments, or the skill was triggered by a plain request), take the request from the user's message instead. Accept either the `company | subject | competitors` form or plain language ("Waymo's wireless patents, compared with Tesla"). If the company or subject is missing, ask before doing anything else.

**Paths.** Everything this skill needs ships in its own folder (the folder holding this `SKILL.md`), referred to below as `SKILL_DIR`:
- `scripts/`: `fetch_patents.py`, `fetch_metadata.py`, `fetch_abstracts.py` and `odp_client.py` (Python 3.9+, standard library only). Run them by absolute path (`python3 "$SKILL_DIR/scripts/fetch_patents.py" ...`) from the user's working directory.
- `references/report-format.md`: CSV columns and the report template. Read it at Step 7, not before.
- `assets/`: the report annotation layer.

**Working files.** Put every intermediate file (application-number lists, raw search results, metadata, abstracts, claims, helper scripts you write) in `.patent-search/[company-slug]-[subject-slug]/` under the working directory, created at the start of Step 3 (e.g., `--output .patent-search/apple-inc-noise-cancellation/app_numbers.txt`). Never write them to the working directory itself. Only the CSVs and reports from Steps 7–8 go in the working directory. Leave the working folder in place at the end, so the report can be rebuilt without re-fetching, and mention it in Step 9.

**API key.** All USPTO calls need an Open Data Portal (ODP) API key. The scripts and `odp_client.get_api_key()` read it from the `USPTO_API_KEY` environment variable, then from a `.env` file in the working directory. Check for it before Step 1 (`[ -n "$USPTO_API_KEY" ] || grep -qs '^USPTO_API_KEY=' .env`). If neither has it, ask the user for a key (free at https://data.uspto.gov/apis/getting-started) and suggest they export it or put it in `.env`. Never pass the key as a command-line argument, and never print it.

Parse the request to identify:
- **Company name**: the exact legal name or common name used in USPTO records (e.g., "Apple Inc", "3M Company", "International Business Machines")
- **Subject area**: the technology or topic to search within (e.g., "noise cancellation", "battery technology", "large language models")
- **Competitors** (optional, third `|`-separated field, comma-separated): companies whose portfolios to compare against in the same subject area.

**Hard cap: at most 3 competitors.** If more are given, stop before any searching and ask the user to choose 3. There is no override. Each competitor multiplies the API and Google Patents calls.

---

## Patent status terminology (use consistently in every output)

Never use "patents" loosely to mean "everything found". Every count, CSV row and report statement must say which of these stages it refers to:

| Stage | Public? | Visible to this skill? | Meaning |
|---|---|---|---|
| **Issued patent** | Yes | Yes | Granted and enforceable. |
| **Published application (pending)** | Yes | Yes | Nonprovisional published by the USPTO (normally ~18 months after earliest priority date), still under examination. Not enforceable. |
| **Published application (abandoned)** | Yes | Yes, excluded by default | Published, then dropped. |
| **Unpublished (confidential) nonprovisional** | No | No | Pending but not yet published (inside the 18-month window, or filed with a non-publication request). |
| **Provisional application** | No | Title only, once claimed | Placeholder that secures a filing date for 12 months. Never examined or published. ODP lists a provisional (type `PROVSNL`, usually "Provisional Application Expired") once a published filing claims priority to it; the titles hint at upcoming work. Unclaimed provisionals are invisible. |
| **Foreign patents and applications** | Varies | Partly | EPO and national offices are outside this USPTO-based search. PCT applications filed through the U.S. receiving office do appear in ODP (type `PCT`). |

Provisional and PCT records found in ODP are never CSV rows. Count them, and use the most recent provisional titles, in the coverage section.

Consequences:
- The search sees issued patents and published applications only. It can never give a company's total filings.
- Recent activity is systematically under-counted: anything filed in roughly the last 18 months is mostly invisible, and provisionals are invisible until a published filing claims them.
- Absence of published filings in an area means "no public patents", not "no filings".

---

## USPTO ODP access rules (apply to every ODP call)

ODP allows **one request in flight per API key** (concurrent calls with the same key are blocked with HTTP 429) and 4–15 requests per second depending on call type. The Documents API (`/applications/{n}/documents` and its downloads) has a weekly cap of 1.2 million calls; no run comes close.

- **Never send ODP calls in parallel.** No parallel tool calls that hit `api.uspto.gov`, no backgrounded `curl`s, no thread pools.
- **Route every call through the bundled rate-limited client.** Use the scripts (`fetch_patents.py`, `fetch_metadata.py`), or, for ad hoc calls (entity discovery, claim and document downloads), Python that adds `$SKILL_DIR/scripts` to `sys.path` and imports `get_api_key`, `odp_get` and `odp_get_json` from `odp_client`. The client holds a machine-wide lock, so it also serializes against other scripts and agents on the machine. It enforces at least 0.3s between requests and retries 429s with backoff. The `curl` examples below show query syntax only; don't use raw `curl` loops for bulk calls.
- **Follow download redirects immediately.** Signed download URLs expire within seconds, so never collect download links to fetch later. `odp_get` follows redirects within the same call.
- **Prefer Google Patents for document text** (abstracts, claims). Use the ODP Documents API only for filings Google Patents doesn't have yet.

## Step 1 — Discover and confirm assignee entity names

Patent records use precise legal entity names that may differ from the company name the user provided, and a company may appear under multiple names (historical renames, subsidiaries, acquired entities).

Query the USPTO Open Data Portal API through `odp_client`. The query syntax:

```bash
# Search by assignee name text (covers all historical assignees including reassigned patents)
curl -s --get \
  --data-urlencode 'q=assignmentBag.assigneeBag.assigneeNameText:"[Company Name]"' \
  --data-urlencode "limit=5" \
  "https://api.uspto.gov/api/v1/patent/applications/search" \
  -H "X-Api-Key: $USPTO_API_KEY"

# Also try first-word variants to surface related entity names
curl -s --get \
  --data-urlencode 'q=assignmentBag.assigneeBag.assigneeNameText:[first word]*' \
  --data-urlencode "limit=5" \
  "https://api.uspto.gov/api/v1/patent/applications/search" \
  -H "X-Api-Key: $USPTO_API_KEY"
```

From the results, inspect the `assignmentBag[].assigneeBag[].assigneeNameText` fields to find all unique entity names related to the target company. Exclude obvious false matches.

Present the list to the user:

> I found the following legal entity names in USPTO records that appear to be related to **[Company Name]**. Which should I include in the patent search?
>
> - [ ] Entity Name A
> - [ ] Entity Name B (possibly a subsidiary or acquired company)
> - [ ] Entity Name C (historical name before [year] rename)
>
> I've pre-selected the ones that look most likely — let me know if you'd like to add or remove any.

Pre-select the most obvious matches. Wait for the user's confirmation before continuing. Use all confirmed entity names in all subsequent searches.

**Competitors:** run the same entity discovery for each competitor and present all companies' entity lists in one confirmation, so the user approves everything at once.

---

## Step 2 — Generate and confirm search terms

Before searching, generate two kinds of terms for the subject area. Patent terminology often differs from common usage, so draw on technical synonyms, upstream/downstream concepts (e.g., "mesh topology" if the topic is "wireless mesh") and naming conventions from academic or standards literature.

- **Title keywords (used in the USPTO search):** 1–3 words each, in the vocabulary patent titles actually use (e.g., "remote assistance", "teleoperation", "mesh network"). Single words match as prefixes ("antenna" matches "antennas"); multi-word terms match as exact phrases within the title, so a long, descriptive phrase finds nothing. No punctuation or parenthetical acronyms. Favor broad, common terms that over-include: the abstract review in Step 4 is the real relevance gate. Aim for 4–10.
- **Relevance concepts (used only in the Step 4 abstract review):** fuller descriptions of what counts as in scope (e.g., "remote vehicle assistance over wireless links"). Never put these in the USPTO query.

Present both lists to the user:

> Here are the search terms I'll use to find patents related to **[subject area]** for **[Company Name]**:
>
> **Title keywords (USPTO search):** [term 1], [term 2], [term 3], ...
>
> **Relevance concepts (abstract review):** [concept 1], [concept 2], ...
>
> Should I proceed with these, or would you like to add, remove, or change any terms?

Wait for the user's response before continuing. Incorporate any edits they request, then confirm the final term list before moving to Step 3.

---

## Step 3 — Search for patents

Use the USPTO Open Data Portal API to retrieve all applications for each confirmed assignee entity. This is the most comprehensive approach — it finds all issued patents and pending/abandoned applications by assignee name.

**Primary approach — USPTO ODP API:**

```bash
# Get all applications for each confirmed entity (use assignmentBag for maximum coverage)
curl -s --get \
  --data-urlencode 'q=assignmentBag.assigneeBag.assigneeNameText:"[Entity Name]"' \
  --data-urlencode "limit=100" \
  --data-urlencode "offset=0" \
  "https://api.uspto.gov/api/v1/patent/applications/search" \
  -H "X-Api-Key: $USPTO_API_KEY"
```

The response contains a `count` field with total matches and `patentFileWrapperDataBag` array. Each item includes `applicationNumberText` and `applicationMetaData`. Paginate with `offset=100`, `offset=200`, etc. if count exceeds 100.

Collect all `applicationNumberText` values. **Deduplicate** across queries.

**For large portfolios (total count > 200):** Fetching abstracts for hundreds of unrelated patents in Step 4 is impractical. Use title keywords to narrow to a manageable candidate set first:

```bash
# Narrow by title keywords — treat this as approximate, not as a relevance filter
curl -s --get \
  --data-urlencode 'q=assignmentBag.assigneeBag.assigneeNameText:"[Entity Name]" AND (applicationMetaData.inventionTitle:[single-word keyword]* OR applicationMetaData.inventionTitle:"[multi-word keyword]")' \
  --data-urlencode "limit=100" \
  "https://api.uspto.gov/api/v1/patent/applications/search" \
  -H "X-Api-Key: $USPTO_API_KEY"
```

Prefer `fetch_patents.py --keywords`, which builds this query correctly. In hand-built queries, always quote multi-word keywords: unquoted, only the first word is matched against the title and the rest match any field, which floods the results (an unquoted five-word term matched 623 of Waymo's ~3,400 filings, mostly unrelated; quoted "remote assistance" matched 34, all relevant).

Use broad keywords that over-include rather than under-include — the abstract review in Step 4 is the real relevance gate. Title keywords only determine which patents get evaluated; they do not determine which patents are retained.

**Important: HTTP 404 means zero results, not an error.** The USPTO ODP API returns a 404 response (with body `{"code":"404","message":"Not Found"}`) when a query matches no records. This is normal — treat it as an empty result set and continue. Do not abort the search or report it as a failure.

**Supplemental — Google Patents web search (for very small or niche portfolios):**

If the API returns no results for all terms (e.g., very old company predating ODP coverage), fall back to:
- `site:patents.google.com "[Entity Name]" [search term]`
- `[Entity Name] patent [search term] US issued OR published`

Build a working list of up to 100 unique application numbers.

**Competitors:** repeat this step for each competitor with the same confirmed search terms (title keywords included if the subject area is narrower than the full portfolio). Apply the same 100-filing hard cap per competitor. If a competitor exceeds it, narrow with title keywords; don't raise the cap. Then run Step 4 (metadata, abstracts, relevance filter, status classification) on competitor filings too.

---

## Step 4 — Fetch patent details

For each application number in your list, retrieve structured details from the ODP metadata endpoint. Use `fetch_metadata.py` (it calls this endpoint for every number in a file); the raw call is:

```bash
curl -s \
  "https://api.uspto.gov/api/v1/patent/applications/[applicationNumberText]/meta-data" \
  -H "X-Api-Key: $USPTO_API_KEY"
```

From the `applicationMetaData` object, extract:
- `patentNumber` — if present, the patent was issued (format it as `US{patentNumber}B2`)
- `inventionTitle` — official title
- `inventorBag[].inventorNameText` — full inventor names
- `grantDate` — for issued patents (year is the first 4 chars)
- `filingDate` / `earliestPublicationDate` — for published applications
- `applicationStatusDescriptionText` — "Patented Case", "Abandoned", "Pending", etc.

**For abstracts:** The metadata endpoint does not return abstracts. Fetch abstracts from Google Patents:
```
https://patents.google.com/patent/US[patentNumber]/en
```
Use `fetch_abstracts.py` on the `fetch_metadata.py` output; it fetches each issued patent's page with a delay between requests. For pages it misses, extract the abstract by hand, keeping a 0.5–1s delay between requests.

**Assignee verification:** Check `assignmentBag[].assigneeBag[].assigneeNameText` and confirm at least one entry matches the confirmed entities. Discard if it doesn't.

**Relevance filter:** Base the relevance decision on the **abstract**, not the title. Titles are written to be broad and claim-covering; they often match search terms that don't reflect the invention's actual subject. The abstract describes what the invention actually does and is the correct basis for inclusion or exclusion. Judge each abstract against the confirmed relevance concepts from Step 2.

Read each abstract and ask: does this patent address a problem or technique within the stated subject area? If not, discard it regardless of what the title says.

Watch for these common false positive patterns that title-based searches cannot distinguish:

- **Sensor hardware vs. communications** — Terms like "antenna", "radio", "transceiver", and "signal" appear in both wireless communications patents and sensing/radar patents. An abstract describing phased-array radar returns or LIDAR signal processing is not a wireless communications patent. Check whether the abstract describes communicating data between systems (relevant) or measuring/detecting physical phenomena (not relevant, unless sensing is the subject area).
- **Same legal name, different company** — A company recently founded or rebranded may share a legal name with an older unrelated entity whose patents remain in assignment records. If the abstract describes a completely different industry (e.g., consumer goods, medical devices), discard the patent.
- **Polysemous keywords** — "Mesh" matches network topology patents and structural/material patents. "Antenna" matches communication antennas and physical mounting structures. "Radio" matches wireless RF communication and RF sensing. The abstract resolves the ambiguity; the title does not.

**Status classification** (use these exact labels):
- `applicationStatusDescriptionText` contains "Patented Case" or "Patent Expired" → Status = "Issued"
- Has a publication number (`earliestPublicationNumber`), no `patentNumber`, and status is not abandoned → Status = "Published Application (Pending)"
- Status contains "Abandoned" → Status = "Published Application (Abandoned)"; exclude unless the user specifically requested abandoned applications
- No `patentNumber` and no publication number → unpublished; exclude it from the CSV, but count it in the coverage section

**Claims (issued patents of the primary company only):** for every retained issued patent, fetch the claim text. Skip published applications, because their claims are likely to change during examination. Skip competitor filings too.
- **Issued patents on Google Patents:** from the same Google Patents page as the abstract. Claims sit in `<section itemprop="claims">`, one `<div class="claim">` per claim. A claim containing a `<claim-ref>` is dependent; one without is independent.
- **Recent grants not yet on Google Patents:** from the USPTO file wrapper. Call `GET /api/v1/patent/applications/{applicationNumberText}/documents`, take the latest `CLM` (Claims) document (the claims as issued, not as originally filed), and download its XML option with `odp_get` (it arrives as a tar archive containing the XML). Fetch one patent at a time; never in parallel.

Record per patent: total claims, independent claims, the full text and word count of each independent claim, and the number of limiting clauses ("wherein", "such that", "configured to") in each. Stay within the existing 100-filing cap.

**Public-disclosure check:** if the company is public or has filed for an IPO, search its latest 10-K or S-1 for a patent count disclosure (typically phrased "we held N issued U.S. patents ... N patent applications pending ... including N provisional"). If found, record the figures and the as-of date for the coverage section in Step 8.

---

## Step 5 — Generate readable summaries

For each retained patent, write a 2–3 sentence plain-English summary drawing on the title and abstract:
- **Sentence 1:** What problem or need does this invention address?
- **Sentence 2:** What is the invention — what does it do or how does it work at a high level?
- **Sentence 3 (if needed):** What is notable or distinctive about the approach?

Write for a technically literate reader who is not a lawyer. Avoid patent jargon ("claim", "embodiment", "wherein", "comprising"). Use plain, direct language.

---

## Step 6 — Categorize the portfolio

Review all retained patents holistically. Create between 5 and 12 logical categories that capture the main themes across the portfolio:
- Categories should be distinct and non-overlapping
- Each should have a short descriptive name (e.g., "Signal Processing", "Hardware Integration", "User Interface", "Power Optimization")
- Choose categories that would help someone quickly understand the shape of the portfolio

Assign each patent to 1–2 categories. If a patent clearly spans two themes, list both separated by a semicolon. Do not force patents into more than 2 categories.

---

## Step 7 — Write the CSV

Read `references/report-format.md` now (in this skill's folder). Its "CSV files" section defines the exact columns, in order, for both CSVs.

Save the CSV to the **current working directory** as `[company-slug]-[subject-slug]-patents.csv`, where slugs are lowercase and hyphen-separated (e.g., `apple-inc-noise-cancellation-patents.csv`). Use standard CSV quoting.

**Competitors** (only if competitors were given): also write `[company-slug]-[subject-slug]-competitors-patents.csv`, as specified in the reference.

---

## Step 8 — Write the narrative report

Follow the "Narrative report" section of `references/report-format.md`: section order, writing rules, per-section content, appendices, the HTML template and the annotation layer. Write the report twice, both to the **current working directory**:
- `[company-slug]-[subject-slug]-report.md`
- `[company-slug]-[subject-slug]-report.html` (self-contained, with the annotation layer from `assets/` inlined)

The reference also covers responding to reader comments left in the HTML report, when the user asks later.

---

## Step 9 — Report to user

After writing the CSV and both report files, tell the user:
1. All output filenames (three, or four with a competitors CSV), the number of issued patents and the number of published applications (stated separately), and what the search cannot see (unpublished applications, provisionals, foreign filings), with any 10-K/S-1 figures for comparison
2. A list of the categories from the CSV, each with a count of patents assigned to it
3. Filing counts by year (from the chart), noting the incomplete recent window
4. The claim-breadth split (Broad / Moderate / Narrow) for issued patents and the broadest patent, noting that the analysis is experimental
5. 1–2 sentences pointing to the most notable finding in the narrative report, and, if competitors were compared, the sharpest contrast
