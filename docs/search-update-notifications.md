# Search update notifications

## Problem

The public site follows `main` through a separately managed custom-host deployment.
Publishing to GitHub Pages does not prove that this host has updated. The repository
has an IndexNow verification file but no automatic update notification step.

## Behavior

- AC-1: Prepare a notification plan from the built sitemap and its canonical,
  indexable HTML pages. Reject foreign hosts, query strings, fragments, aliases,
  missing files and `noindex` pages. Preparation makes no network request.
- AC-2: Compare page fingerprints with the last accepted notification state.
  Submit only new or changed canonical pages. A first run has no baseline and
  verifies all current pages. State loss can require another baseline submission.
- AC-3: Before submission, require the live sitemap to match the planned sitemap,
  the hosted verification file to match its key, and every candidate's public
  HTML to match its planned content. Compare text, search metadata, structured
  data and links; image encoding and analytics scripts do not affect this check.
  Recheck the sitemap after page verification. Wait within a fixed deployment
  window; a mismatch or request failure prevents submission.
- AC-4: Send at most 10,000 URLs per IndexNow request. Record HTTP responses and
  the source revision. Update state only for batches with HTTP 200 or 202. A 202
  receipt means ownership validation is pending. Neither response proves crawling
  or indexing. Do not automatically retry an ambiguous POST failure.
- AC-5: On pushes to `main`, prepare the plan during the existing build. After
  deployment, restore the last notification state, verify the custom host and
  submit changes. Cache state and retain a separate receipt artifact. Pull
  requests never submit notifications. A notification failure fails its job;
  it does not roll back the published site.
- AC-6: Refresh the existing reviewed editorial-date manifest using
  [its provenance procedure](editorial-modification-dates.md). Preserve titles,
  visible prose, original trial dates, evidence, outcomes and scores. Do not
  assign dates to unsupported page families or infer dates from build time.

```mermaid
flowchart LR
  B[Build reviewed site] --> P[Prepare canonical page plan]
  P --> D[Deploy site]
  D --> V[Verify custom host and changed pages]
  S[Last accepted state] --> V
  V --> N[Notify IndexNow]
  N --> R[Save receipt and accepted state]
```

## Out of scope

Google Indexing API submission, automated Search Console UI requests, deleted-URL
notifications, page-copy changes, new trials, and promises about indexing time.
Google bulk discovery continues through the existing sitemap and Search Console.

## Decisions

Use `python -m arena.reporting.indexnow prepare` and `send`. The `prepare` command
accepts `--site`, `--output` and `--revision`. The `send` command accepts `--plan`,
`--state`, `--receipt`, `--wait-seconds` and `--poll-seconds`. It requires
`--submit` to send notifications. Without that flag, it only reports candidates.
Use the existing public key file and the shared `https://api.indexnow.org/indexnow`
endpoint. Keep an accepted-state cache per production host in GitHub Actions.
The state and receipt contain public URLs and fingerprints, not account tokens.

The reviewed date manifest remains an explicit authoring step. A later content
change still requires its own provenance refresh; the build never substitutes
the build date for an omitted editorial date.

## Tests

`tests/test_indexnow.py` covers plan identity checks, unchanged-page suppression,
image/analytics independence, live-deployment and key mismatches, failed POSTs,
accepted and pending-validation receipts, and dry runs. Existing editorial-date,
localization and search-discovery tests cover AC-6. Verify the production sitemap,
date stamps, protected content and actual submission receipt before reporting
this release complete.

Official references: [IndexNow protocol](https://www.indexnow.org/documentation),
[Google recrawl requests](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)
and [accurate sitemap dates](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).
