# Six-language synchronization

Status: translation, independent language review and local publication checks
complete; prepared for PR review. No merge or deployment has been performed.

## Source and scope

Spanish, Arabic, French, Brazilian Portuguese, Japanese and Korean now use the
reviewed English in PR #69 (`d26650a25e79a307e2ce782012592b89163ccc89`).
This change targets the branch of PR #69 while that PR remains open. Merge #69
first, then retarget this PR to `main`.
English and Chinese authored sources are unchanged. Six language subagents
wrote the translations; six different subagents reviewed them. No external
translation API, model service or machine-translation website was used.
Original prompts, replies, code, technical literals, evidence, scores and public
URLs remain fixed. No trial was run.

The shared renderers and route publisher produce 251 paired English and Chinese
sources. Their translation parser requires 6,613 distinct message keys. Each
locale now has all of them: 1,605 new translations and 5,008 retained translations
whose exact English keys are unchanged. The new source text contains 38,527
English words. All 5,389 preexisting catalog values were preserved, including
381 keys outside the current required set. Each catalog now has 6,994 entries.

The local audit inputs retain stable unit IDs, exact English keys and page
contexts. Their hashes were checked after resource-routing corrections; the
translation inputs were not regenerated during review.

## Independent review

Every new English/translation pair was reviewed, including titles, descriptions,
table text and explanatory paragraphs. Reviewers recorded the IDs they read,
saved confirmed corrections with before/after values and reasons, and reread
each correction against English. Exact repeated text was reused only after
equality checks; differing text and parameters were checked separately.

| Language | Newly translated | Independently reviewed | Unique keys corrected in review | Result |
| --- | ---: | ---: | ---: | --- |
| Spanish | 1,605 | 1,605 | 33 | Pass |
| Arabic | 1,605 | 1,605 | 109 | Pass |
| French | 1,605 | 1,605 | 56 | Pass |
| Brazilian Portuguese | 1,605 | 1,605 | 24 | Pass |
| Japanese | 1,605 | 1,605 | 29 | Pass |
| Korean | 1,605 | 1,605 | 56 | Pass |
| Total | 9,630 | 9,630 | 307 | Pass |

Counts refer to changed message keys, not separate underlying problems. For
example, one Arabic correction changed the same published-design prefix in 51
messages. The early Japanese draft capture also preceded one final terminology
change by its author. The reviewer checked and accepted that value; it is
recorded separately from the 29 reviewer corrections.

Confirmed corrections included these technical distinctions:

- Resource protection during Agent operations must not become protection of
  the Agent itself.
- Directory-entry names include file names and subdirectory names.
- A handle held by another process is distinct from a process ID or a handle
  to that process.
- Job cleanup does not restore a process that was terminated.
- No positive saved-image count over a recording timeline does not mean every
  counter was absent or visibly zero.
- A published design description is distinct from an enforcement mechanism
  established by a trial.

The 5,008 reused required keys were not part of this fresh language review.
Their values remain unchanged. Three preexisting verbatim English logs also
remain unchanged. Numeric spelling differences, such as English words becoming
Japanese or Korean digits, were checked for equivalent meaning. Optional style
suggestions were kept separate from confirmed errors. The Humanizer review
preserved facts, attribution, conditions, assessments and necessary repetition.
This was subagent review, not native-speaker human copyediting.

```mermaid
flowchart LR
 E[Frozen English and page context] --> A[Dedicated language author]
 A --> R[Different language reviewer]
 R --> C[Record and reread corrections]
 C --> V[Verify every new ID and retained value]
 V --> S[Update reviewed source signatures]
 S --> P[Check rendered pages and search metadata]
```

## Publication behavior

The [multilingual specification](multilingual-website.md#current-english-synchronization-2026-12-20)
records the source-selection decision. A catalog matching the current source
pair translates that pair, even when a deferred source exists. A catalog that
matches only the declared baseline retains that baseline. Selection is per
language and page. Missing messages reject the selected page, and changed or
unmatched source revisions remain stale.

All six catalogs now match the current 251 source pairs. Signatures were updated
only after all six reviews passed and the coordinator verified exact ID
coverage, correction records and unchanged preexisting values. Each catalog
records the frozen English revision, review scope, date and method.

## Local publication checks

The snapshot uses the normal shared renderers and route rewriter before
localization and analytics. Evidence hashes use the report exporter's exact
record serialization. Real article resources and static files were included.
For unavailable recording files, the URL identity map follows the export
contract and each record's declared paths. No placeholder media, download or
export manifest was created. A separate check used the strict set of resources
present before route publication and confirmed all 251 source-pair signatures.

Replaying the frozen catalogs with the normal deferred sources reproduced 209
published pairs and 42 stale pages per language. Those stale pages were the 38
case hubs and four category pages. After synchronization, each language has:

| Check | Result per language |
| --- | ---: |
| Published source pairs | 251 |
| Unavailable translations | 0 |
| Case hubs | 38 |
| Category pages | 4 |
| Result-detail explanations | 159 |
| Agent/category hub explanations, including Agent category aliases | 24 |
| Pages with original preformatted evidence preserved | 251 |
| Pages with shared media URL references preserved | 251 |

Canonical URLs, language codes and Arabic RTL markup passed. Every page has the
eight language alternates plus `x-default`; all 2,008 edition pages have exact
reciprocal links whose targets exist locally. English and Chinese prose hashes
are unchanged after excluding language controls and alternate links. The local
sitemap increased from 1,508 to 1,760 canonical URLs; all 252 restored case and
category URLs are included. These are local publication results, not live
indexing or traffic measurements.

Local audit files are under `artifacts/research/six-language-sync/`: frozen
inputs, author notes, reviewed-ID sets, findings, source-routing checks,
`finalization.json`, `baseline-validation.json` and `snapshot-validation.json`.
The catalogs and this document retain the completion summary.

## Regression checks

RED: the new current-source priority test failed because the page was omitted.
The missing-current-message test failed because it was classified as stale
instead of incomplete. Both failures reproduced before implementation.

GREEN: all 45 relevant tests passed. They cover localization, language controls,
machine-readable exports, public routes, detail publication and search
discovery. Existing deferred behavior remains covered. The changed-baseline
fixture now makes the current source distinct, so it actually
tests deferred invalidation rather than rejecting an independently valid current
translation. No rejection assertion was removed.

```text
PYTHONPATH=src python -m unittest tests.test_localization tests.test_language_picker tests.test_machine_readable tests.test_public_urls tests.test_detail_publication tests.test_search_discovery
```

Catalog coverage, retained-value comparisons, technical literals, numeric
meaning, URLs and `git diff --check` passed. Local document links and heading
anchors were checked. English/Chinese templates, articles, original records,
profiles and scoring inputs have no changes in this task.

## Limits and source follow-up

The local check validates text and URL routing. Result recording bytes were not
exported or verified. A full media build and browser layout review were not
performed; the sparse checkout lacks required recording files.

Review also found an existing English related-link label, unit
`765c65fd72ff2f0a`: “Service stopping: can a background service be interrupted?”
It links to the scheduled-task case. The translations preserve the frozen
English label and URL. The label needs a separate English/Chinese source edit;
it was not changed during this translation pass.
