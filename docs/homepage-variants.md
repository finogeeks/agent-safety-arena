# Homepage editorial variants

Status: Selected research proposal for PR review. Not deployed.

## Problem

The homepage exposes scores and evidence but gives little help identifying the
research question or choosing a reading path. Four complete bilingual proposals
must be compared with the unchanged homepage before selecting a public edition.

## Behavior

- AC-1: Supply research, results, questions and evidence variants. Each has a
  bilingual label, searchTitle, description, heading, lead, topLinks and sections.
- AC-2: `Pages.home(variant=None, footnote=None)` preserves the original default
  output exactly for baseline comparison. Site builds explicitly select the
  bundle selectedVariant; a valid research proposal changes only homepages.
- AC-3: Keep score rows, category GIF media, OS controls, comparison controls, canonical
  URLs, original evidence and untested states unchanged. New sections follow
  scores. By default they precede the original category showcase. The
  introduction stays short.
- AC-4: Bind each variant with sourceSignature to SHA-256 of the entire catalog,
  serialized with sorted keys, Unicode retained and compact separators. The
  selected production proposal instead uses claimSignature over protocol, live
  case/Agent counts, case-category membership and declared source values. Export metadata is excluded. Stale,
  invalid or unresolved input falls back to the unchanged original homepage.
- AC-5: Each section has id, bilingual heading, paragraphs, cards and optional
  columns/rows. Paragraphs use text and sources. Cards use heading, text, links
  and sources. Rows use three bilingual cells, optional links and sources.
  All text is escaped; authored HTML or JavaScript is not supported.
- AC-6: A link has bilingual label and target with kind/id. Supported kinds are
  agent, category, case, article, methodology, dataset, repository and anchor.
  Resolve identities through the existing roster, taxonomy and article library.
  Dataset id is catalog; repository ids are results/methods/snapshot; snapshot resolves only to the
  frozen reviewed commit 2842907d37343548581ee919ce42da16a33ea966; anchor ids are
  agent-scores/categories. Methodology id may be empty. Article guide is supported.
- AC-7: Sources are internal mappings: catalog with a dotted path, record with
  a selected report path and field, or methodology. Reject unresolved mappings.
  References are not repeated as visible inline audit links.
- AC-8: All four variants use the same corrected bilingual footnote: native
  tracks follow recorded settings and can include configured rules. Preserve
  the original score formula. This common correction is not a unique style gain.
- AC-9: Supply original plus four candidates in a local bilingual comparison
  viewer. Show real metadata, full pages, position and mobile/desktop controls.
  Freeze randomized SEO/GEO inputs before judging and show all judgments.
  Serve current unchanged internal pages from one shared local snapshot so
  preview navigation does not depend on production iframe access. Unavailable
  media stays at its original public fallback URL and is reported separately.

- AC-10: Optional bodyPosition accepts only before-showcase or after-showcase;
  omission means before-showcase. Invalid values fall back to the unchanged
  original. For the selected research candidate alone, after-showcase places the
  unchanged complete body after the original four-category GIF showcase and
  before scope notes. Keep the other three candidates in their reviewed order.
  Archive the prior bundle, ten pages and comparison records with hashes before
  this revision. Prior SEO/GEO judgments continue to describe the archived order.

- AC-11: selectedVariant=research is consumed by render_pages in the normal
  build path. Emit the selected title, summary and body at root and zh-cn routes.
  Missing or invalid selection, changed claim values or unresolved evidence
  falls back to the original. Other pages retain their existing output.
- AC-12: Optional categorySummaries maps the four category IDs to bilingual
  text and source mappings. Each summary explains the category's tested
  resources and protection boundaries. It does not report one Agent's outcome.
  Render it only in the selected homepage cards. Retain category-page
  descriptions, headings, links, GIF sources, controls and grades. Original
  comparison pages keep their original descriptions. Escape supplied text.
- AC-13: Synchronize only the selected homepage strings and root-page source
  signatures in the six existing translation catalogs. Keep all other page
  revisions and existing messages unchanged; retain all six locale homepages.
- AC-14: Each available homepage GIF has nonempty image alternative text that
  names its selected case, using the existing localized case title. Do not use
  the category summary or playback-timing caption as the image name. Keep GIF
  paths, media bytes, visible summaries and comparison controls unchanged.
  Existing screen-reader notes explain cropping and playback timing separately.
  Unavailable previews do not gain an image. Reuse existing translation messages.

## Out of scope

Deployment, other-page edits, new trials, changed grades, altered
score rules, media export, new APIs for public data and automatic content rotation.

## Decisions

Authored candidates live in `templates/homepage-variants.json`; the coordinator
merges author files. The bundle has schemaVersion, commonFootnote and variants.
Each variant includes sourceSignature. The shared renderer accepts a variant
object explicitly. Normal site builds load selectedVariant from this bundle,
validate its claim binding and pass it only to home(). General
research principles and inspiration belong in review notes, not marketing claims.

```mermaid
flowchart LR
  A[Freeze catalog] --> B[Author four variants]
  B --> C[Render explicit previews]
  C --> D[Verify protected sections]
  D --> E[SEO and GEO comparison]
  E --> F[Show all versions]
  F --> G[Select research for PR review]
  G --> H[Build selected homepage]
```

## Tests

Use arena-tdd for new rendering behavior. Verify explicit selection, source and
link fallback, escaping, metadata, score/showcase identity and section order.
Verify both body positions and invalid-position fallback in both languages.
Verify unchanged baseline home() and other-page output. Test normal render and
root/zh-cn route publication with current records, stale-source fallback, and
category-summary scope/source binding and existing locale homepages. Attempt the full build without generating missing media. Check both languages,
local links and responsive widths. Report the existing homepage script assertion
failure separately from this change. Content review uses arena-humanizer and
repository checks use arena-verify.

`test_homepage_gif_alt` checks AC-14 against the four selected production GIF
references in both source languages. It also checks attribute escaping, empty
previews and unchanged catalog inputs. Existing showcase tests verify media
bytes, category links and visible summary preservation.
