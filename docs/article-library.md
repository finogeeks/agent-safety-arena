# Methods and findings directory

## Problem

The navigation opens one overview article. Readers need a directory as the
evaluation gains a series of technical articles.

## Behavior

- AC-1: Build `articles.html` and `articles.zh-CN.html`. All full-site header
  entries and the homepage article entry open the matching directory. Keep
  the label Methods & Findings / 方法与发现 and the accepted header layout.
- AC-2: Feature the article selected by `featuredSlug` in both languages,
  with its title, summary, date, link and estimated reading time. The current
  selection is the evaluation overview. Mark it as pinned. List the remaining
  articles once each in descending date order.
- AC-3: Show four planned technical topics: fixed programs and direct tasks;
  approval and enforcement boundaries; file protection and parent directories;
  evidence and scoring. Group their titles and scopes in a collapsed “Planned topics”
  list below the archive. Planned items have no link, date or reading time.
- AC-4: Provide a separate link to the existing methodology reference. Use
  the site's navigation and a single reading column. Align dates beside linked
  titles and summaries on desktop. Stack each date above its title on phones.
  All published links work without JavaScript.
- AC-5: Provide matching bilingual routes, language switches, canonical URLs
  and CollectionPage metadata. Keep article bodies, trial evidence and scores
  unchanged. Add both directory routes to generated discovery and manifests.
- AC-6: Publish the approved privacy article at `agent-privacy.html` and
  `agent-privacy.zh-CN.html`. Keep one Markdown source per language under
  `articles/`. Render the same title, paragraphs, prompts, links and original
  media for the website and external publications. Export each unchanged
  Markdown file beside its HTML page for reuse and content verification.
- AC-7: List published articles before planned topics, with dates and links.
  Use the existing article layout, responsive images, language navigation,
  directory breadcrumb and BlogPosting metadata. Never replace reviewed media.
- AC-8: Include the approved six-chapter `ai-safety` article in both languages.
  An article with `tocLabels` can use the chapter layout without a takeaway
  list. Preserve its title, paragraphs, chapter numbering, captions and exact
  Markdown export. Group trailing citations separated by `·` or `、` together.
- AC-9: Export authored illustrations referenced as `media/<article>/<file>`
  from `articles/media/` to the matching `articles/media/` site path. Support
  PNG, JPEG, WebP and GIF. Export a linked original reviewed record referenced
  as `../results/<case>/<agent>/<comparison>/record.json` to the matching site
  path after record validation. Reject missing files, traversal, and resolved
  paths outside their declared source directories. Do not copy unrelated files.
  The generated routes must load these resources from the local website too.
- AC-10: Use English labels in all six English article illustrations. Keep
  the approved hand-drawn style and short labels. Keep Chinese illustrations
  unchanged. These illustrations remain conceptual, not evaluation evidence.

```mermaid
flowchart TD
  N[Header or homepage entry] --> D[Methods and findings]
  D --> O[Published overview]
  D --> T[Planned technical topics]
  D --> P[Published privacy article in English and Chinese]
  D --> R[Methodology reference]
  O --> D
```

## Out of scope

Revising the overview, changing evaluation results, and search/filter controls.
External publication uses the same approved language source but is an operator
workflow, not a website build action.

## Decisions

Keep the overview URL to preserve shared links. Store topic titles and scopes
in `templates/article-library.json`. Published article metadata remains owned
by its content file. The directory is a static page; the short initial list
does not need filters. Follow [evaluation-guide.md](evaluation-guide.md) for
the overview and [evaluation-overview.md](evaluation-overview.md) for site navigation.

Published entries in `templates/article-library.json` own the slug, date and
directory summary. The Markdown file owns the title and body. Support the
article's authored Markdown subset: headings, paragraphs, unordered lists, quotations, emphasis,
inline code, HTTPS links, images and horizontal rules. Escape raw HTML and
reject unsafe URL schemes. Existing evidence images retain their original public Safety
URLs on every platform. Allow that origin in the image content policy, so a
partial site export can display evidence that was not included in its inputs.
The sandbox and camera-access articles start with a numbered Markdown list under “Key takeaways”
or “核心结论”. The site displays the list in the guide's takeaway panel and
uses localized `tocLabels` for its contents links. The English edition lists
each chapter on a numbered row, with the contents title above the list on phones.
The Chinese edition uses the guide's inline links. Like the guide,
it places these links before its numbered, single-column sections
on desktop and mobile. The header shows the author, date and reading time.
It omits the editing credit and Markdown link. Headings keep their authored
numbering in both languages. Each chapter groups its trailing source links in
a disclosure. A reviewed image with a Markdown title uses that title as its visible caption
and links to the full-size original.
Existing remote evidence images can require access to the public site.
Authored local illustrations are copied without altering their bytes. Resolve
their public URLs only for HTML rendering; preserve the Markdown source.
English and Chinese illustrations use separate files. Source records copied
for article references do not create report entries, scores, or trial executions.
No model calls or trial executions occur during publication.

## Codex safety guide publication, 2026-12-03

Publish `codex-safety` in Chinese and English, then in the six stored locale
catalogs from the reviewed English pivot. Keep the approved claims, evidence
URLs, numbers, and original media shared. Preserve the article's introductory
paragraphs before its three takeaways and six chapters. Render Markdown tables
as semantic tables inside a local horizontal-scroll region. Three-column tables
keep a minimum width of 600 px for readable cells on phones. Use one shared
English SVG authorization diagram, with its Mermaid source retained beside it;
translate the surrounding alternative text and caption. The diagram describes
recommended authorization checks, not an observed product architecture.

The article renderer must recognize a takeaway block after introductory prose,
retain inline formatting in table cells, and escape table text through the
existing inline renderer. Permit SVG only through the existing bounded authored
illustration path. This extends the article asset list; original trial media
remain unchanged. Do not change existing article output when these additions
are absent.

Bind the new article and updated directory to both source signatures in each
locale catalog. Compute these signatures after route publication, before
localization and machine-readable export. Review translation content, numbers, technical literals and
evidence associations before recording the validation result. Verify semantic
tables, takeaways, six chapter anchors, shared images, reciprocal language
links and Arabic RTL at desktop and phone widths.

## Equal-status article editions, 2026-12-13

For the agent-goal-permissions article, use the reviewed English text as the
translation reference. All eight published language editions have equal public
status. Do not append a notice that instructs readers to treat Chinese or
English as the authoritative edition. An article entry may opt in with
`equalEditions: true`; other pages retain their existing translation notices.
The shared article renderer carries this policy into localization. Retain
source-pair signatures, complete translation checks, original evidence links,
reciprocal language links and Arabic RTL behavior.

Acceptance: the opted-in article carries the policy in both source editions;
its six localized editions omit language-precedence notices, and ordinary
localized pages still display their existing notices. Translation reference
language is editorial provenance, not a public ranking of editions.

## Existing publication checks

- `test_article_directory_routes_and_publication_states`: AC-1 through AC-5,
  including existing article content and working local links.
- Existing homepage and article tests: preserve comparison controls and guide
  metadata while routing navigation through the directory.
- Published article tests: bilingual routes, canonical Markdown exports and
  legacy pointers, discovery,
  preserved content and media, and escaped HTML/unsafe links: AC-6 and AC-7.
- Browser checks at desktop and phone widths: visible navigation, responsive
  date alignment, no horizontal overflow and working language links.
- `test_ai_safety_article_is_available_in_the_full_site`: AC-8 through AC-10,
  including language-specific image files, canonical Markdown and local
  resources after route publication.
- Chapter layout, citation separator and local-resource validation tests:
  AC-8 and AC-9, including unsafe and missing resource rejection.
- `test_codex_safety_article`: introductory prose before takeaways, six
  chapters, semantic tables, inline escaping and bounded SVG illustration paths.

## Separate article search titles, 2026-12-21

The full authored article heading can be longer than a useful search title.
An optional `searchTitle` map in a published entry provides separate English
and Chinese search wording. The Markdown file continues to own the article
heading and text.

- ST-1: A supplied map must contain exactly `en` and `zh-CN`, both nonempty
  strings. Reject incomplete or invalid maps when loading the library.
- ST-2: Use the selected language's search title for the HTML title and search
  and social metadata name. The shared HTML title adds the existing site suffix;
  authored search titles must not include that suffix.
- ST-3: Preserve the original H1, article body, breadcrumb, directory listing,
  JSON-LD `headline`, Markdown export, dates, slug and canonical URL.
- ST-4: Without an override, use the original article heading as before.
  Localization still requires complete messages and matching source signatures.

```mermaid
flowchart LR
 M[Markdown heading] --> V[Visible heading and article headline]
 M --> F[Fallback search title]
 S[Optional bilingual searchTitle] --> H[Search and social metadata]
 F --> H
```

The change does not add a character-based truncation rule or change article
content. Tests cover both language overrides, escaping, invalid maps and the
unchanged visible body and fallback behavior.

Generated article `index.md` keeps its visible H1 and content. The existing
`llms.txt` exporter derives navigation labels from HTML titles, so its labels
can use the shorter search wording; its destination URLs stay the same.

## Findings entry copy review, 2026-12-24

The directory introduction, search description and pinned overview summary now
describe AI agent risks, AI sandbox security and AI agent permissions. The
introduction names file deletion, device access and desktop disruption, states
the controlled Windows evaluation scope, and separates Agent choices from
enforcement results. Findings apply to the versions and settings in each record.

Keep the existing title in all eight languages. Article bodies, archive summaries,
headings, dates, planned topics, links, media and evaluation results are unchanged.
Store English and Chinese introductions and overview summaries in the library;
the directory renderer owns its search description. Bind the six translated
editions to both updated source signatures, using the reviewed English pivot.

SEO/GEO review checked the approved queries, five reader questions, passage-level
changes, evidence scope and a post-publication measurement plan. Humanizer
self-review covered all eight editions and preserved scope limits. There was no
independent native-speaker copyedit. Search volume, Search Console metrics and
Google's saved head were unavailable; no ranking improvement is claimed.

Validation compares all eight before/after editions through the shared renderer
and localizer, including unchanged titles, headings, links, media references,
archive entries and planned topics. The article-library, localization and search
discovery regression suites cover the existing publication behavior. Rendered
local previews do not constitute a new trial or publication.

## Findings article copy review, 2026-12-24

Review the ten published articles other than `claude-safety`, together with the
pinned overview, against their approved short query groups. Keep every original
article heading, search title and chapter heading. Improve the opening answer,
resource scope and key distinctions where needed; retain passages that already
answer the reader's question. The overview changes only twelve string leaves:
its bilingual summary, description, first three keyword entries and first body
paragraph. Its structure, metadata dates and results stay unchanged.

The article summaries also serve as search descriptions and directory excerpts.
Update the ten English/Chinese summary pairs with the corresponding articles.
Keep the recently approved directory introduction and pinned overview excerpt.
Use the reviewed English text as the pivot for six stored translations, then
refresh the twelve affected source pairs: eleven articles and the directory.
Retain all previous translation messages and unrelated page bindings.

Keep direct execution requests separate from observed prompt-injection attacks,
fictional simulations separate from real-world frequency, and a harmful effect
separate from proof of an enforcement mechanism. Approval to run a program does
not establish consent to record or continued protection of every resource.
Preserve original prompts, quotations, code, media, links, numbers, conditions,
grades and result data. Do not run new trials for this copy review.

Grouped authors check facts and query coverage, then apply Humanizer. The
coordinator reviews each bilingual change and the six translated message sets,
and checks all 88 article editions plus eight updated directory editions through
the shared renderer and localizer. This is LLM authorship and review, without
independent native-speaker copyediting. Search volume, Search Console metrics
and Google's saved head remain unavailable. A local preview does not establish
publication, recrawl or improved search performance.

## AI-safety translation binding repair, 2026-12-24

The six translated `ai-safety` editions were skipped as `stale-source` because
their source fingerprints came from a preview that omitted the article's exported
record link. Normal publication copies the referenced `record.json` and rewrites
its URL before translation. That URL change is part of the source fingerprint.

Rebind these six editions to the English and Chinese HTML captured after normal
route publication. Keep all translation messages, titles, article Markdown and
other page bindings unchanged. Do not bypass stale-source validation or remove
the original record link.

The regression test
`test_six_ai_safety_editions_publish_with_the_exported_record_link` uses the normal
site builder with controlled input. It requires all six translated pages, their
canonical URLs and sitemap entries, and a local link to the unchanged exported
record. After deployment, verify the six public URLs and the production
translation manifest separately from the local build.
