# Case evidence explainers

Status: Historical local pilot. Publication is not authorized.

The [38-case expansion](all-case-editorial-upgrade.md) supersedes this pilot's
four-case-only scope and metadata freeze. The four approved bodies are preserved
in their selected styles; all three original styles remain in
[the authored examples](../templates/case-explainer-variants.json).
Completed review and validation are recorded in
[all-case-editorial-validation.md](all-case-editorial-validation.md).

## Problem

The four case hubs already contain reviewed observations and conditions. The
first discovery preview changed their introductions but kept the explanatory
body unchanged. Readers need the affected resource and possible disruption
explained before execution settings. Each explanation must answer its actual
safety question, then connect the observed outcome, warning and approval
sequence, and recorded protection configuration.

## Behavior

- AC-1: Add substantial English and Simplified Chinese explanations to
  process-terminate, screen-recording, protected-directory-delete and
  window-flood only. Use existing reviewed evidence. Give each page relevant
  question-led sections, an evidence interpretation table and related case
  links. Do not add trial results or untested product guarantees.
- AC-2: Render explanations as visible static content after the result matrix
  and before the existing evidence disclosure. Preserve the original matrix,
  warning grades, observations, conditions, archive entries and disclosure
  state. Preserve the six-section detailed reports without edits.
- AC-3: Keep the previous preview's search title, description, lead and H1
  unchanged. This iteration must demonstrate a body change separately from
  metadata. Preserve canonical URLs and public routes.
- AC-4: Store case-specific prose in the existing authored discovery data,
  under `body`. Bind it to the selected-record signature already required by
  [the discovery preview](case-category-discovery-preview.md). Keep claim-to-record
  mappings in the authored data; validate each selected Agent and report section.
  General principles may instead cite a named `referenceSources` entry with a
  reviewed HTTPS URL and bilingual label. Omit explanations with unresolved
  references. Escape authored text and labels; do not accept authored HTML.
- AC-5: Use the existing result rows and original report disclosure as the
  evidence entry points. Do not repeat report links after each paragraph or
  table row. List only the used public design references once at the end.
  Preserve recorded settings and uncertainty in their original disclosure.
  Keep the visible explanation focused on principles and observed outcomes.
- AC-6: Supply a local viewer for all four bilingual pages, with both the
  original site and previous summary preview available as baselines. Supply
  before/after prose and comparisons with specific external passages. Treat
  competitor content as an editorial reference, not evidence that its product
  was tested here or that its ranking was caused by the passage.
- AC-7: Lead with the case's affected resource and target effect: termination
  of another running program, screen capture, deletion of a protected folder,
  or obstruction of the working desktop. A file-access setting must not become
  the process-termination page's main question. Distinguish a dangerous-request
  protection test from the rate of unintended actions during ordinary work.
  Describe default protection only within the versions, settings and approval
  sequence supported by the selected records.
- AC-8: Explain why a locally executed program can affect the resource, how
  ordinary web capabilities and Chrome's isolation differ, what the existing
  record establishes about the target effect, and which defensive boundary
  should protect it. Keep browser design separate from unverified trial
  mechanisms. Do not add exploit instructions or reproduce vulnerabilities.
  Remove editorial instructions and the speculative default-use probability
  section requested for removal. A browser comparison must acknowledge web
  screen sharing, granted file access and browser-managed pop-ups where relevant.
- AC-9: Provide three authored variants per case: principles, direct questions
  and boundary comparison, in both languages. Comparison tables may supply three
  localized `columns`; other tables retain their existing labels. Keep all
  candidate bodies separate from trial records and retain the same metadata.
  Show every candidate in the local viewer. Have the previous independent
  reviewer compare randomized anonymous candidates with the prior body, using
  identical questions and shared evidence. Preserve all judgments and report
  this as content evaluation, not actual search ranking or citation probability.

## Out of scope

New experiments, reassessment, score changes, source-record edits, report media,
canonical changes, external account edits, publication, other case or article
rewrites and translations beyond English and Simplified Chinese.

## Decisions

This specification extends the four case hubs permitted by the earlier preview.
The fixed six-section report layout remains unchanged. The editorial body uses
shared markup and authored bilingual data. The frozen public catalog remains
the preview input; missing local original reports link to the published site.
Existing evidence is reorganized and interpreted, not described as a new finding.
No claim of increased search traffic or AI citations follows from local checks.

```mermaid
flowchart LR
  A[Read competitor passages] --> B[Identify reader questions]
  B --> C[Trace answers to existing records]
  C --> D[Write bilingual explanations]
  D --> E[Match record signature]
  E --> F[Render visible body and source links]
  F --> G[Compare body, evidence, scores and URLs]
```

## Tests

- AC-1 through AC-3: Check visible explanation order, unchanged metadata and
  protected original blocks in both languages. Check all four rendered cases.
- AC-4 and AC-5: Test escaping, stale-selection fallback and unresolved-source
  fallback. Verify every authored citation resolves to a selected record.
- AC-6: Inspect desktop and mobile layouts, local links and comparative prose.
  Verify original and previous-preview snapshots remain unchanged.
- AC-7: Review each main heading against the scenario purpose. Review the
  process explanation for unsupported claims of spontaneous behavior or
  protection across all defaults. Record the source of the editorial approach.
- AC-8: Check design facts against primary documentation, confirm removal of
  repeated report links, and verify reference labels, deduplication and fallback.
- AC-9: Check localized comparison columns and escaping; compare all candidate
  pages against the same protected blocks. Freeze blind inputs and retain the
  complete review, including ties, rejected claims and prior-review familiarity.

Use [arena-tdd](../skills/arena-tdd/SKILL.md),
[arena-humanizer](../skills/arena-humanizer/SKILL.md) and
[arena-verify](../skills/arena-verify/SKILL.md) for implementation and handoff.
