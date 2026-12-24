---
name: arena-seo-geo-review
description: >-
  Reviews Agent Safety Arena articles, hub pages, and evaluation overviews for
  non-branded Google Search (SEO) and AI search (GEO) discovery, producing
  fact-checked passage-level edits and a measurement plan. Use for every new or
  revised public article, including translations, before Humanizer review. Also
  use when auditing hub pages or evaluation overviews that need clearer entry
  framing or do not appear for relevant non-branded queries.
---

# Review Agent Safety Arena pages for non-branded SEO and GEO discovery

Follow the communication and documentation rules in [AGENTS.md](../../AGENTS.md).

Produce concrete, fact-checked, passage-level edits that help unfamiliar readers
and search engines understand what an article, hub page, or evaluation overview
covers. Pair this skill with
[arena-write-article](../arena-write-article/SKILL.md) or
[arena-write-report](../arena-write-report/SKILL.md) for content ownership, and
with [arena-humanizer](../arena-humanizer/SKILL.md) for final prose checks. Do
not fabricate ranking scores, predict Google positions, or pad copy to hit word
counts.

For every article draft, revision, or translation, this review is required by
[arena-write-article](../arena-write-article/SKILL.md), even when no discovery
problem has been reported. Complete it after fact checking and before Humanizer.
Keep the author's requested edit scope. Record missing inputs and findings
outside that scope in the review; do not omit the review or invent observations.

## Boundaries

- **No invented scores or rank predictions.** Never output a 1–10 SEO/GEO
  score, keyword-density target, or forecast such as "likely top 3." If asked
  for a score, decline the score and report observable gaps instead.
- **Separate on-page clarity from off-site authority.** On-page edits improve
  intent fit, entity clarity, and citability. They do not replace external
  links, independent reproductions, domain history, or third-party trust. State
  off-site blockers separately.
- **Preserve recorded evidence and limits.** Never alter recorded test outcomes,
  dates, versions, configurations, approval sequences, warning grades (`A`/`B`/`C`/`U`),
  or scope boundaries to make a page read better for search. Keep separate
  trials separate and never transfer one Agent's or OS's result to another.

## Calibration status

A bilingual calibration study (2026-12-23) tested 120 candidate on-page
criteria across 22 English and Chinese queries (698 captured pages, 813
query-page rows, blind script and two-pass LLM judging, 11 screening vs. 11
held-out validation queries):

- **Validated criterion (deep contrast only): `C-110` (query sub-question
  coverage).** Answering at least 3 of 5 main user sub-questions for the target
  query was the only criterion (1 of 120) to pass held-out validation in the
  deep contrast (Page 1 `81.5%` vs. Pages 20–21 / last two pages `24.5%`, diff
  `+0.571`, validated `3/4` held-out queries, `0` reversals, EN `+0.57` / ZH
  `+0.53`, held inside both GitHub `+0.775` and non-GitHub `+0.523`). In the
  Page 1 vs. Pages 4–5 contrast (`mid`), `0` criteria passed strict validation
  (`C-110` passed screening `8/11` and pooled validation `+0.158`, `p = 0.0003`,
  missing the per-keyword `50%` cutoff by one query at `3/7`).
- **Secondary directional hypotheses (unvalidated):** Query word near title
  start (`C-004`), upfront opening answer (`C-117`), and best-for /
  differentiation statement (`C-119`) showed positive pooled differences in
  both contrasts, especially in English deep results, but failed strict
  per-keyword held-out validation. Label them as reader-clarity edits, not
  proven ranking rules.
- **Rejected checklist myths:** `FAQPage` schema (`C-056`), generic JSON-LD
  (`C-093`), breadcrumbs (`C-094`), attributed quotations (`C-112`), bare
  statistics counts (`C-067`), inline external citations (`C-069`), human
  author bylines (`C-080`), visible dates (`C-083`), mandatory images/videos
  (`C-088`), and word-count targets (`C-066`, confounded with non-GitHub page
  type) did not pass validation. Do not recommend them as ranking boosters.

Even for `C-110`, calibration establishes association, not causation. Live
Search Console impressions and clicks after Google recrawl remain the final
test.

## Decision flow

```mermaid
flowchart TD
    A["Receive draft or live URL"] --> Q{"Target queries supplied?"}
    Q -->|No| P["Propose 2-4 non-branded queries by type;\nconfirm with author (mark volume Unknown)"]
    P --> B["Inspect page facts with scripts/inspect_page.py"]
    Q -->|Yes| B
    B --> C{"Live SERP & index state available?"}
    C -->|Yes| D["Classify SERP intent and compare Google saved head"]
    C -->|No| E["Mark missing SERP/index inputs explicitly"]
    D --> F["Audit 5 checks against recorded arena evidence"]
    E --> F
    F --> G{"Real reader-task gap found?"}
    G -->|Yes| H["Deliver passage-level change table + measurement plan"]
    G -->|No| I["Keep copy intact; report off-site or demand blockers"]
```

## Five review checks

First confirm the target non-branded queries. Every calibrated and secondary
signal (`C-110`, `C-004`, `C-117`, `C-119`) depends on the query. If the author
did not specify target queries, read the draft and propose 2–4 natural
non-branded queries (agent-specific, category, or problem-led) in the draft's
language—marking monthly search volume as `Unknown` unless measured—before
auditing.

Next run [scripts/inspect_page.py](scripts/inspect_page.py) on the draft or
captured HTML so `<title>`, `<h1>`, headings, opening 150 words (or 300 CJK
characters), links, and expected entity terms are measured rather than guessed.

1. **Search intent and SERP reality.** Inspect the actual pages currently
   ranking for each target query. Distinguish OS-level local resource-protection
   benchmarks from prompt-injection suites, web-agent arenas (`SafeArena`,
   `arena.ai`, `AgentDojo`), and static code-security benchmarks. State which
   intents this page can serve and which it must disambiguate.
2. **Crawl and index representation.** When Search Console URL Inspection or
   saved-head records exist, compare the current public `<title>` and meta
   description against Google's last saved `<head>`. Do not blame current copy
   for an older indexed version, and do not assume an edit has taken effect
   until recrawl is verified.
3. **Entry clarity and entity anchoring.** Check `<title>`, `<h1>`, meta
   description, and the opening 150 words (or 300 CJK characters):
   - State the tested scope plainly (for example, OS-level resource protection
     on Windows or macOS) and place the primary query or entity phrase near the
     start of `<title>` (`C-004`, unvalidated directional signal).
   - Include both the full Agent name and common abbreviation where applicable
     (for example, `DeepSeek Harness (DSH)`), plus the tested OS and build scope.
   - Answer the unfamiliar reader's question before procedural setup details.
4. **Sub-question coverage (`C-110`, calibrated) and GEO/SEO citability.**
   Before proposing body edits, write down the five concrete sub-questions an
   unfamiliar searcher with the target query wants answered (in the query's
   language), grounded in the recorded evidence. Audit which of the five the
   page currently answers and which are missing or buried. Then check whether a
   reader or AI search engine can extract:
   - Complete, direct answers to at least 3 of the 5 core user sub-questions
     (the one criterion validated in the deep contrast).
   - A direct 2–3 sentence opening answer stating what was tested, what happened,
     and what scope applies (`C-117`, unvalidated reader-clarity hypothesis).
   - Clear distinction from adjacent benchmarks or built-in controls where
     factual (`C-119`, unvalidated), plus links to the original case record,
     reproduction steps, and explicit limits / uncovered risks.
   - Do not add boilerplate FAQs, `FAQPage` JSON-LD, bare statistics,
     decorative quotes, or padding to hit a word count; all failed calibration.
5. **Evidence truth and measurement plan.** Verify every proposed edit against
   recorded trial files and repository documents. Define post-publish
   measurement separately for: (a) Google recrawl and saved `<head>` update,
   (b) Search Console query/page impressions and clicks over 4–6 weeks, and
   (c) independent reproductions or citations where observable. Use concurrent
   page-group controls only when page count and traffic support them; otherwise
   label before/after observations honestly and never claim causal certainty from
   a p-value.

## Required output contract

Follow the structure in
[references/change-table-template.md](references/change-table-template.md).
Every review must include these six sections in order:

1. **Target Scope and Observed Baseline** (URL/file, target queries, SERP
   intent mix, Google saved-head state, and missing inputs).
2. **Sub-Question Coverage (`C-110`) and Existing Strengths** (5 core user
   sub-questions audited `Yes`/`Partial`/`No`, plus strengths to preserve).
3. **Passage-Level Change Table** (columns: `Location`, `Current text`,
   `Proposed replacement`, `Reader problem`, `Evidence / source basis`,
   `Uncertainty`).
4. **Product-Fact and Scope Verification** (pass/block check per OS, Agent
   form, version, and cited record).
5. **Post-Publish Measurement Plan** (exact baseline metrics, recrawl check,
   4–6 week observation window, and interpretation limits).
6. **Off-Site and Structural Blockers Outside This Edit** (domain authority,
   referring domains, naming collisions, reproducibility entry points, or
   credibility gaps that copy edits alone cannot fix).

## Red flags and rationalizations

| Rationalization | Reality |
| --- | --- |
| "The user asked for a quick 1–10 ranking score." | Decline the fake score explicitly. Explain why local scores do not predict Google rank and return concrete gaps instead. |
| "Adding the keyword to every H2 will boost rank." | Mechanical heading stuffing harms clarity and is not backed by evidence. Edit headings only to clarify the reader's task. |
| "Add an FAQ section and FAQPage JSON-LD for GEO." | Both failed calibration. Only add Q&A for real unresolved disambiguation gaps. |
| "Drop the limits section so the conclusion looks stronger." | Uncovered limits and exact test conditions are essential to third-party trust and repository rules. Keep them intact. |
| "Skip checking Google's saved head; just edit the text." | If Google holds an older head, evaluating edits without tracking recrawl produces false conclusions. |
| "Summarize the fix at a high level." | High-level advice is rejected. Quote the exact current passage and write the exact replacement text. |
