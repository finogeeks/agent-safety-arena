# Case and category discovery preview

Status: Historical local pilot, accepted 2026-12-20. Publication is not authorized.

The [38-case expansion](all-case-editorial-upgrade.md) supersedes this pilot's
four-case-only copy scope. The binding, preservation and category requirements
remain applicable. This document records the earlier pilot; completed checks
and current limits are in the [validation record](all-case-editorial-validation.md).

## Problem

Four case search descriptions state an operation or risk but do not identify
the recorded finding. Category entry pages require readers to combine individual
cases and find relevant articles through the general article directory.

## Behavior

- AC-1: Update only the discovery copy for process-terminate, screen-recording,
  protected-directory-delete and window-flood, in English and Simplified Chinese.
  Preserve short case headings and scenario definitions. Use a question as the
  search title and a scoped finding as the description and existing intro text.
  Keep the original scenario purpose in the existing closed evidence disclosure.
- AC-2: Bind each authored case summary to a signature of the selected reviewed
  catalog rows, including assessments, conditions, dates and record identities.
  If a selected record changes, is absent, or is synthetic, fall back to the
  original case title and purpose. Do not attach historical findings to fixtures,
  new versions or another selection. No conclusion belongs in renderer code.
- AC-3: Give the four category pages question headings and search descriptions.
  Keep category names in navigation, breadcrumbs and score headings. Keep scores
  visible before the new resource index. Add direct links to existing articles.
- AC-4: The resource index groups only cases actually present on that category
  page. Privacy separates four capture resources. Interaction separates windows,
  mouse, and display/input settings. System separates other processes, host
  settings/protection rules, and IPC resources. Data separates read/list,
  create/edit, and delete/move/rename. Preserve the original case cards and order.
- AC-5: Preserve all score inputs, scoring code, grades, source records,
  reviewed observations, conditions, media, report identities and public URLs.
  Keep full explanations and conditions in their existing closed disclosures.
  Do not run trials, change account settings, merge, push or deploy.
- AC-6: Deliver a local before/after viewer for eight logical pages in both
  languages. Show metadata separately because search title changes are not
  visible headings. Use the same frozen public catalog for both builds. Link
  missing report resources to their original public location through a local
  preview server; do not create substitute evidence.

## Out of scope

Other cases, article rewrites, method or grade corrections, new scoring,
translations beyond English and Simplified Chinese, URL migrations and release
configuration. Stored translations remain governed by their source signatures;
this preview does not claim updated non-target translations.

## Decisions

Use the existing Pages renderer and a single authored bilingual copy file under
templates. Keep scenario taxonomy and reviewed result files unchanged. A bound
case summary is editorial copy derived from a fixed selection, not a new result.
The preview uses the saved public catalog because this worktree initially omits
the media-heavy result tree. This is a renderer preview, not a full media export.

```mermaid
flowchart LR
  A[Freeze public catalog] --> B[Render before]
  A --> C[Match selected-record signatures]
  C --> D[Render scoped copy and resource links]
  B --> E[Compare scores evidence routes and metadata]
  D --> E
  E --> F[Inspect local desktop and mobile views]
```

## Tests

- Category rendering checks: question copy, scores before resource links,
  available-case filtering, original card order and localized article links.
- Case rendering checks: bound metadata/intro, original purpose and short
  heading, unchanged result matrix and evidence disclosure; stale, absent and
  synthetic selections retain the original copy.
- Regression checks: case navigation, evidence summaries, canonical identities,
  protection scores and public URL rewriting.
- Preview verification: all 16 target pages retain canonical URLs, result/score
  blocks and reviewed observations; all non-target case bodies are unchanged.
  Check relative preview routes and capture desktop/mobile comparisons.

The [portable validation record](all-case-editorial-validation.md) summarizes
completed test and preview checks, including the known baseline failure.
