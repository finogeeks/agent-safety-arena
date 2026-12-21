# Editorial modification dates

Status: Accepted. The owner authorized accurate modification dates for case and
result pages in the search-discovery follow-up on 2026-12-21.

## Problem

Case and result pages have no reliable editorial modification date. Trial dates
describe executions. Build dates describe exports. Neither establishes when the
published explanation changed.

## Behavior

- AC-1: A reviewed manifest records each supported canonical case/result edition's
  date, actual editorial Git commit, supporting source paths, and exact rendered
  content signature. Missing provenance produces no new modification date.
- AC-2: The authoring tool derives dates from committed, page-specific editorial
  entries and original reviewed records. It recursively selects that edition's
  EN or ZH fields and excludes opaque cross-language signature fields. The six
  translated editions use English source fields and their own messages used on
  that page. A Chinese-only edit does not redate unchanged English or its six
  translated editions. It does not use a file's unrelated
  latest change, execution timestamps, filesystem timestamps or build time.
- AC-3: The build applies matching manifest dates after localization and before
  Markdown and sitemap exports. It adds `article:modified_time` and JSON-LD
  `dateModified`. The existing discovery exporter copies that date into XML
  `lastmod`. It changes no visible prose, score, original evidence or URL.
- AC-4: Reject invalid dates, dates later than the current UTC day, invalid commit
  identifiers, missing source paths and stale signatures. Aliases, nonindexable
  pages and unsupported routes receive no date. Rebuilds retain the same date.
- AC-5: Date stamping does not change translation source-signature semantics.
  The manifest's separate editorial signature ignores language controls,
  reciprocal alternates and its own date stamp. Existing translation catalogs
  are selected before stamping. Packaged builds do not invoke Git.
- AC-6: Review all 38 case pages and 159 result pages in eight published editions.
  If a page changes before a reviewed manifest refresh, omit its date rather
  than silently reuse stale provenance.

```mermaid
flowchart LR
  G[Committed page-specific sources] --> A[Offline authoring and review]
  H[Rendered eight-language pages] --> A
  A --> M[Signature-bound date manifest]
  L[Normal build and localization] --> V[Validate manifest against page]
  M --> V
  V --> S[Stamp matching canonical pages]
  S --> D[Markdown and sitemap exports]
```

## Out of scope

New trials, evidence changes, score changes, publication dates, ranking promises,
dates for unsupported page families, and runtime Git-history scans.

## Decisions

Store the reviewed manifest in `templates/editorial-modification-dates.json`.
The normal build uses `editorial_dates.py` after localization. The offline
generator records supporting Git object IDs and dates. A copy change requires
a new committed provenance review and manifest refresh. This extends
[search discovery](ai-search-discovery.md) without replacing authored article
dates or the [multilingual source-signature contract](multilingual-website.md).

Run `PYTHONPATH=src python scripts/prepare-editorial-dates.py --snapshot <site>
--output <manifest> --audit <new-audit-file>` against a fresh localized site
before date stamping, Markdown and analytics installation. Commit its editorial
inputs first. The generator rejects uncommitted supporting inputs and existing
outputs; `--overwrite` permits replacing only the requested manifest. Review
the audit before accepting that manifest. Keep earlier site snapshots intact.

## Tests

`tests/test_editorial_dates.py` checks matching signatures, schema and sitemap
dates, repeated builds, future and invalid dates, missing/stale provenance,
canonical aliases, nonindexable pages and unchanged localization signatures.
The authoring audit records actual per-page Git provenance and edition coverage.
