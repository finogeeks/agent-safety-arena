# Search indexing for supporting files

## Problem

The 2026-12-25 Search Console export lists 801 crawled but unindexed URLs:
588 JSON files, 199 Markdown files, six tool logs and eight HTML pages.
All 801 URLs respond with HTTP 200. None of the supporting files supplies an
indexing response header. Search results should use the canonical HTML pages;
supporting files must remain available for verification and AI retrieval.

## Behavior

- AC-1: Include a Cloudflare Pages `_headers` file in every site artifact.
  Apply `X-Robots-Tag: noindex` to `/*.json`, `/*.md`,
  `/*/native-tools.txt` and `/*/finshield-tools.txt`. A splat covers nested paths.
- AC-2: Keep the supporting files accessible. Preserve their bytes, links,
  download behavior and the existing `robots.txt` crawl policy.
- AC-3: Apply no new indexing restriction to HTML, media, scripts, styles,
  `robots.txt`, `llms.txt` or the IndexNow verification file. Preserve the
  existing canonical identities, sitemap and untested-Agent exclusions.
- AC-4: Include the header file's hash in the site manifest. Standalone report
  export keeps its existing behavior.
- AC-5: Verify actual response headers on the custom host after deployment.
  An artifact or a successful GitHub Pages deployment alone does not establish
  that Cloudflare applied the rules. Submit Search Console validation only
  after checking the deployed behavior, and report its actual receipt.

```mermaid
flowchart LR
  B[Build site and header rules] --> T[Test scope and preserved files]
  T --> D[Deploy the artifact]
  D --> H[Verify custom-host responses]
  H --> V[Submit Search Console validation]
  V --> M[Observe recrawl and indexing separately]
```

## Out of scope

New trials, evidence edits, page-copy changes, crawler blocks, search-removal
requests, and promises of indexing or report counts. An attachment moving from
one exclusion reason to another is not a newly indexed HTML page.

## Decisions

Use HTTP response headers because these resources are not HTML. Keep crawler
access open so search engines can read the rule. Keep `llms.txt` and the existing
AI-readable Markdown links usable. This decision extends the hosting-header
deferral in [search discovery](ai-search-discovery.md).

Cloudflare Pages documents support for a `_headers` file in the static build
output. GitHub Pages does not apply this file; the custom host needs a live
check. If the host does not apply it, record the gap and inspect its deployment
configuration before claiming success.

## Tests

`tests/test_public_urls.py` checks the built header rules against nested
supporting files and public HTML, discovery and media URLs. It checks the
manifest hash, crawl access and unchanged evidence. Existing search-discovery
and Markdown tests check canonical identities, sitemap scope and readable
exports. A production check verifies the header on the 793 exported supporting
URLs, plus representative HTML and discovery resources.

References: [Google indexing response headers](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
and [Cloudflare Pages headers](https://developers.cloudflare.com/pages/configuration/headers/).
