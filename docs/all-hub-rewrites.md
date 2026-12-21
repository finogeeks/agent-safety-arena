# Category and Agent hub rewrites

Status: Reviewed bilingual candidates selected for production publication.

## Problem

Extend the accepted WorkBuddy and Data explanations to three other tested Agent
hubs and three category hubs. Preserve the existing results and reading paths.

## Behavior

- AC-1: Compare original and rewritten English and Chinese editions for four
  tested Agents and four categories: 32 root-page editions.
- AC-2: Apply each Agent explanation to its four category-expanded aliases,
  preserving the original canonical identity and expanded state: 96 pages total.
- AC-3: Change only authored introduction, metadata and inserted explanation.
  Preserve scores, case rows, resource groups, navigation, evidence and media.
- AC-4: During local comparison, leave all 207 normal production outputs intact.
  For publication, change only the eight selected English and Chinese hub families
  and their Agent aliases. Keep untested Agent pages and other outputs intact.
  Validate source mappings, target identities and escaped text before compilation.
- AC-5: Supply an eight-page bilingual comparison viewer with original/rewrite,
  reading-position and desktop/390-pixel controls. Keep navigation in its edition.
- AC-6: Freeze inputs for separate metadata and complete-text SEO/GEO reviews.
  Include folded information; editorial preference is not measured search impact.
- AC-7: Store the final reviewed copy in `templates/hub-explanations.json` and
  consume it during normal site builds. Publish each candidate's reviewed title,
  description, introduction and body together. The evaluation records metadata
  tradeoffs; no unreviewed combination of old metadata and new body is selected.
- AC-8: Bind each hub to its declared evidence values, protocol, live counts and
  case-category membership with the existing claim-signature mechanism. Missing,
  invalid or stale copy falls back to the original hub. Export timestamps alone
  do not invalidate claims. Unknown or untested Agents keep the original page.
  Also bind the recomputed score catalog, including active phase, selected reports
  and model eligibility, so archiving or excluding a result cannot leave a stale
  numeric claim beside updated scores.
- AC-9: Publish category explanations on page one only, after the score table
  and before the existing resource index. Publish Agent explanations after the
  category scores and before the folded findings. Keep expanded aliases and
  canonical identities unchanged. Escape text and resolve existing link targets.
- AC-10: Preserve existing translation-catalog validation. English and Chinese
  are the selected authored languages in this release. The six other locales
  retain their earlier reviewed hub editions and source bindings; do not update
  their messages or relabel them as translations of the new explanations. Their
  existing routes must not disappear solely because this release changes English
  and Chinese. Changed underlying evidence still invalidates stale translations.

## Out of scope

New public APIs, case/report edits, new trials, changed scores, untested-product
findings, media export and new language support.

## Decisions

The local comparison used a separate artifact compiler and a shared unchanged
snapshot. Production builds load the reviewed authored bundle through the shared
page renderer. Reuse the existing claim validator and escaped section renderer;
the artifact directory is not a production dependency. Preserve public fallback
URLs for unavailable evidence assets. The user's publication and merge request
supersedes the earlier local-only restriction.

During localization, use the unchanged baseline hub source pairs for the six
deferred editions. Validate their stored source signatures and messages against
those pairs, and render translations from those same pairs. Keep the selected
English and Chinese output when binding language controls. This is a deliberate
edition difference, not an update to the translation catalogs. Baseline rendering
must use current evidence and the same production renderer with hub selection
disabled; it must not use an archived HTML snapshot.

```mermaid
flowchart LR
 A[Freeze originals] --> B[Write six hubs]
 C[Accepted two hubs] --> D[Compile eight families]
 B --> D
 D --> E[Verify aliases and protected content]
 E --> F[Independent SEO and GEO review]
 F --> G[Correct factual wording and recheck]
 G --> H[Select reviewed candidates]
 H --> I[Build production hubs and verify preservation]
```

## Tests

Test category insertion and Agent alias preservation, escaping, invalid source
failure and metadata consistency. Check all 96 URLs and new links, the 32 root
metadata rows, canonicals, expanded states, and unchanged production/source hashes.
Record browser checks and any limits separately. Apply arena-humanizer to prose.
For production selection, first demonstrate failing tests for missing hub content.
Verify selected copy in both languages, expanded aliases, stale-source fallback,
irrelevant export changes, escaped text and consistent search metadata. Compare
all unrelated pages with the baseline and retain original score and evidence
markup. Run the site build without executing trials. Record editorial judgments
and their limits in `hub-editorial-validation.md`.
Verify that unchanged translated hub routes remain published with their previous
copy while selected English and Chinese pages retain the new copy. Underlying
source changes must still fail translation validation. Translation catalogs must
remain byte-identical.

The existing Pages workflow also builds pull requests, using the full tracked
media checkout. Its deploy job runs only for the main branch outside pull-request
events. This supplies a build check before the authorized merge; local sparse
checkouts can lack reviewed media and cannot substitute for that full build.

## Six-language synchronization, 2026-12-20

The owner's subsequent request to align the six other editions with reviewed
English supersedes this release's deferred-translation restriction. Reviewed
catalogs select the current source pair; catalogs still bound to a declared
baseline retain that baseline. Source signatures and complete-message checks
remain required. See [the synchronization record](six-language-sync.md).
