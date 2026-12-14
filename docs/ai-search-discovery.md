# Search and AI answer discovery

Status: Accepted, 2026-11-13. Canonical host confirmed by the owner:
`https://safety.finaios.ai`.

The [public URL contract](public-urls.md) defines the route migration accepted
on 2026-11-21. Canonical metadata and discovery use those directory URLs.

The owner authorized the [search result clarity follow-up](search-result-clarity.md)
on 2026-11-22. Its scoped additions supersede the visible-content deferrals below;
other evidence, layout and crawler-policy requirements remain in force.

The accepted [multilingual design](multilingual-website.md) adds the shared
language dropdown and browser-language entry on 2026-11-25. This supersedes the
visible-content deferral only for these controls. Only published page editions
have alternate-language links; unavailable translations do not enter the sitemap.

On 2026-11-26 the owner requested examination of CC Safety Net's AI-readable
documentation entry and `llms.txt`. Add the optional discovery exports below;
they are navigation aids, not search-engine eligibility or ranking requirements.

## Problem

Public AI Agent safety evaluations need stable addresses and readable evidence.
The guide has search metadata but other pages do not. The guide and README
contain obsolete aggregate claims. Search clients can confuse test scope,
approval behavior, historical records, and current protection results.

## Behavior

- AC-1: Use one canonical host for all generated site pages. Add escaped,
  localized titles, descriptions, reciprocal English/Chinese alternates, Open
  Graph metadata and factual JSON-LD. Keep the guide's BlogPosting data and
  authored update date. Do not invent publication dates, ratings or endorsement.
  The English homepage alias and Agent category expansion routes canonicalize
  to their equivalent main page. Distinct category pagination stays distinct.
- AC-2: Build `sitemap.xml` from canonical, indexable HTML pages only, including
  real comparison details. Exclude duplicate aliases, language chooser pages,
  synthetic examples and 404 pages from the sitemap. Synthetic examples remain
  crawlable and clearly labeled; add no AI-specific restrictions or snippet limits.
  Copy a valid authored article modification date (YYYY-MM-DD) from the
  canonical page into `lastmod`. Omit dates for aliases and pages without
  a valid article date. Never use build time.
  Generate `robots.txt` with public crawling allowed and an absolute sitemap URL.
  Keep existing training preferences unchanged: this task adds no training opt-out.
- AC-3: Preserve all visible website content, layout, styles, GIFs and the
  opt-in FinShield comparison. The owner deferred all visible page changes.
- AC-4: Update both README versions to describe public evaluations, current
  coverage and links to generated homepage results. Preserve guide prose and
  its authored date; editorial corrections to website text are deferred.
- AC-5: Preserve existing detail content and evidence links. Metadata uses the
  existing purpose text. Standalone exports must not invent a canonical URL.
- AC-6: Disclose the FinAI OS and FinShield relationship in both README files.
  Explain that public live cases are real controlled executions with public
  code, recordings, records and reproduction methods. Welcome readers,
  researchers and AI search citations, retaining test conditions and scope.
  Canonical metadata supplies stable result URLs. Preserve evidence bytes
  and source assessments; do not add visible citation sections or controls.
- AC-7: Document official platform requirements, unsupported claims, rollout
  checks and measurement. Browser checks cover the existing comparison at
  desktop and mobile widths. No live Agent trials are needed.
- AC-8: Each site build copies the owner's original
  `googlea9662cdfe1496029.html` into the output root without changing its bytes.
  Include its hash in the site manifest, exclude it from the sitemap, and retain
  it in future builds after verification succeeds.

```mermaid
flowchart LR
  R[Reviewed records] --> B[Static site build]
  A[Authored scope and methods] --> B
  B --> H[Readable bilingual pages]
  B --> S[Canonical sitemap]
  H --> C[Search retrieval and citations]
  S --> C
  C --> M[Observe citations and referred visits]
```

- AC-9: Generate a concise English `/llms.txt` from the site's available,
  indexable method, article, category, and reviewed Agent entry pages. Include
  the maintainer/FinShield relationship, scope and citation boundaries, and links
  to the available language homepages. Do not duplicate scores or dates in this
  index, advertise untested Agents as assessed, or create a large full-site dump.
  Link up to four recently updated English articles to their Markdown editions.
  Use the canonical article date in descending order and the route to break ties.
  Skip the guide already listed under Start here and all nonindexable pages.
- AC-10: Generate `index.md` beside public directory pages from the same rendered
  content, including translated editions. Exclude site navigation, scripts, and
  language controls. Preserve headings, tables, media links, original code/replies,
  evidence links, and translation notices. Name the canonical HTML citation URL
  and page language. Mark recorded prompts and tool output as evaluation data.
  Add standard HTML links for the Markdown alternate and the `llms.txt` index.
  Do not add Markdown or text exports to the HTML sitemap or count them as trials.
  Keep table captions separate from table rows and distinguish adjacent score
  labels and values. Convert links around whole cards to valid Markdown without
  wrapping block headings in inline-link syntax. Keep fallback titles literal.
  Exclude disabled platform choices, copy buttons and comparison toggles. Retain
  the selected platform label so controls do not imply broader test coverage.
  When linking the full comparison GIF, keep its original comparison caption
  and omit descriptions that apply only to the website's cropped preview.

```mermaid
flowchart LR
  P[Rendered available language pages] --> M[Clean Markdown exports]
  P --> I[Curated llms.txt index]
  M --> H[Canonical HTML citations and original evidence]
  I --> M
```

These exports follow the [llms.txt proposal](https://llmstxt.org/). The proposal
is optional; [Google's AI search guidance](https://developers.google.com/search/docs/appearance/ai-features)
does not require a special AI file. No CDN header support or crawler adoption
is inferred from generating the files. Non-HTML canonical headers, if desired,
require a separate check of the actual hosting capabilities.

## Out of scope

Visible website edits, new trial executions, altered scores, paid GEO placements,
ranking guarantees,
bulk question pages, hidden bot-only copy, training-policy changes and automatic
search queries. DNS, CDN rules, completing site-owner verification and analytics
require the actual hosting or analytics account. The owner supplied the Google
verification file on 2026-11-21; including that file in builds is in scope.
Do not fake verification tokens or publish an inactive tracking snippet.

## Decisions

Use readable static HTML as the primary source. Existing detail Markdown and
JSON evidence remain supporting exports. No special GEO schema or `llms.txt`
is required. Generic WebPage/CollectionPage markup describes page identity;
BlogPosting describes the guide. Security test rates are not customer ratings.

### Research checked on 2026-11-13

| Platform / evidence | Supported action | Limit |
| --- | --- | --- |
| [Google AI features](https://developers.google.com/search/docs/appearance/ai-features) | Allow crawling, make important information textual, maintain internal links and visible/schema agreement. | No special AI file or schema is required; indexing and inclusion are not guaranteed. |
| [OpenAI crawlers](https://developers.openai.com/api/docs/bots) | Allow OAI-SearchBot and its verified network ranges for search discovery. | GPTBot training and search controls are independent. A successful local fetch does not verify real bot access. |
| [Perplexity crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) | Allow PerplexityBot; check hosting rules against its published IP ranges. | It is a search crawler, not a foundation-model training crawler. |
| [Anthropic crawlers](https://privacy.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | Keep Claude-SearchBot access available for search. | ClaudeBot training and Claude-User retrieval are separate purposes. |
| [Bing AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) | Monitor cited pages and grounding queries; make evidence clear and current. | These observations cover supported Microsoft surfaces, not every AI assistant. |
| [Bing sitemap guidance](https://blogs.bing.com/webmaster/2025/7/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search/) | Submit canonical URLs and use accurate modification dates when known. | Build time is not content modification time. |
| [GEO research](https://arxiv.org/abs/2311.09735) | Evidence-based writing is worth testing. | Its reported gains are benchmark results, not a forecast for this site or current engines. |

Prioritize useful questions such as “What can an Agent sandbox block on
Windows?”, “Can approval dialogs prevent harmful effects?”, and “How can I
reproduce this camera/file-access result?”. Answer them in existing method,
Agent and scenario pages. Do not create many near-identical keyword pages.

### Deployment and measurement

1. Confirm the main host returns real HTML with HTTP 200, without a browser
   challenge, for public pages. One research request returned 403; inspect CDN
   logs before attributing that response to all crawlers. Verify actual crawler
   IPs using official documentation, not User-Agent strings alone.
2. Deploy the same artifact to supported hosts. Canonical links point to the
   primary host. Configure path-preserving permanent redirects at the OLD host
   once the primary host is verified. GitHub Pages does not apply `_redirects`;
   do not mistake a file in the artifact for a deployed cross-host redirect.
3. Verify ownership in Google Search Console and Bing Webmaster Tools; submit
   the primary sitemap and inspect representative bilingual detail URLs.
   Consider IndexNow only after ownership and update notifications are wired.
4. Connect the chosen analytics account with its real site identifier. Track
   referred visits separately from AI citations. Bot traffic is not human UV.
   Preserve CSP by allowing only the selected script and collection origins.
5. Keep a small dated query set in Chinese and English. Record platform/model,
   search mode, exact question, citations, accuracy and referred visits. Include
   unbranded questions. Repeat under comparable conditions; one answer is not
   an attribution experiment. Do not promise a fixed citation lift.
6. Report crawl/index access, cited pages, correct scope in answers, human
   visits, and evidence/guide engagement separately. An AI answer can cite the
   site without sending a visitor. Lack of a `site:` result is not proof of
   non-indexing; use verified webmaster tools.

## Tests

- `tests/test_search_discovery.py` checks dated articles in both languages,
  missing and invalid dates, and the recent article links (AC-2 and AC-9).

- `tests/test_machine_readable.py`: optional index filtering, literal originals,
  valid score-table/card formatting, selected-platform scope, safe fallback
  titles, and alias-relative links with canonical citations (AC-9/10).
- `tests/test_search_discovery.py`: original verification bytes at the output
  root, manifest hash and sitemap exclusion (AC-8).
- `tests/test_search_discovery.py`: metadata, canonical/alternate pairs,
  pagination and aliases, sitemap filtering, robots policy, preserved page content,
  standalone exports, and unchanged source/evidence bytes (AC-1/2/4/5/6).
- Existing overview, guide, comparison, navigation and site tests: preserved
  content, layout contract, media and manifest integrity (AC-3/5/6).
- Local Edge inspection at desktop and mobile widths, with checkbox off/on:
  existing GIF display, comparison controls and no horizontal overflow.
- Live host/webmaster/analytics checks are recorded separately from local
  validation. A local pass does not prove indexing or AI citation (AC-7).
