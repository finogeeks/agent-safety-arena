# Website visit analytics

Status: implementation requested by the owner on 2026-12-14. Google account
creation and its terms confirmation are separate from the website change.

## Problem

Search and AI citation reports do not show what visitors do after they reach
the website. The owner needs visit sources, page views and engagement for the
safety and FinShield websites without mixing the two sites' reports.

## Behavior

The public safety website uses its own GA4 property. The FinShield documentation
website uses another property. Use the real measurement ID issued for each
website. IDs are public tag identifiers, not credentials.

The safety web stream uses `G-STZ3617TM5`, stream `16544149157`, in property
`569550730`. Its reporting timezone is China Time (UTC+08:00). The public ID is
in `src/arena/reporting/site.py`. Collection is limited to `safety.finaios.ai`;
local builds and other hosting domains do not send visits.

- AC-1: Each canonical safety page, including published translations and result
  pages, loads one local analytics controller. Redirects, the language entry,
  Google verification, 404 pages and evidence files do not load it.
- AC-2: The controller makes no Google request before consent. It offers equally
  accessible accept and reject controls and a persistent preferences button.
  It explains Google's collection and links to Google's data-use information.
- AC-3: A refusal, Do Not Track, Global Privacy Control or a host other than
  `safety.finaios.ai` prevents collection. Withdrawal prevents future events
  and removes the site's Analytics cookies. A blocked storage API does not
  break the website or imply consent.
- AC-4: Acceptance sends one page view for the current page. Use only the page
  path and approved campaign parameters; omit fragments and other query values.
  Remove query and fragment from the external referrer. Keep advertising
  personalization and Google Signals disabled. Do not send original prompts,
  evidence contents, visitor names, emails or application credentials.
- AC-5: CSP allows only the Google tag script and the named Analytics collection
  endpoints in addition to its existing sources. Do not add `unsafe-inline`,
  `unsafe-eval`, broad HTTPS sources or advertising hosts.
- AC-6: Add analytics after localization so its code and consent interface do not
  invalidate reviewed translation signatures. Keep evidence bytes, scores and
  source records unchanged. Refresh generated export hashes after HTML changes.
- AC-7: Disable automatic history-based page views in each GA4 web stream. The
  local controller owns page views. Keep other enhanced measurements at their
  defaults, as requested by the owner; do not add custom form-input collection.

```mermaid
flowchart LR
  V[Website visit] --> C{Visitor permits analytics?}
  C -->|No| N[Website works without Google requests]
  C -->|Yes| H{Production hostname and privacy preference permit?}
  H -->|No| N
  H -->|Yes| G[Load Google tag and send limited page view]
```

## Out of scope

Product trials, changes to evidence or scores, advertising campaigns, Analytics
360, Measurement Protocol credentials and historical visit reconstruction.

## Decisions

Use a separate GA4 property per site with the Shanghai reporting timezone.
Consent is specific to each hostname. Load the Google tag only after acceptance;
keep content available after refusal. Decorate pages after localization so
reviewed translation inputs remain stable. Retain the owner's default enhanced
measurements except automatic history page views, which duplicate local routing.

## Tests

Run `node --test tests/analytics.test.mjs` for AC-2 through AC-4 and
`python -m unittest tests.test_site_analytics tests.test_site_not_found` with
`PYTHONPATH=src` for AC-1, AC-5 and AC-6. Build the public website without
executing product trials. Check AC-7 in the actual GA4 data stream. After
publication, check production pages, the consent controls, browser collection
requests and GA4 Realtime. A built tag alone does not prove data receipt.

GA4 measures visits from consenting browsers, not all citations. Consent refusals,
privacy controls and blockers reduce observed visits. It cannot restore visits
from before installation. Keep dates and the Shanghai reporting timezone with
exports; keep visitor identifiers and raw account exports out of the repository.
