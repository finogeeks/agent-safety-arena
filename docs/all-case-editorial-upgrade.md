# All-case editorial upgrade

Status: Accepted for local preview. Publication is not authorized.

## Problem

The four approved case explanations connect observed outcomes to system design
and practical protection. The remaining case hubs need the same level of useful,
case-specific explanation and accurate search copy.

## Behavior

- AC-1: Author English and Simplified Chinese search titles, summaries and visible
  explanations for all 38 published case hubs. Preserve short H1 names and taxonomy.
- AC-2: Allocate one fixed style per case: 23 principles explanations, nine boundary
  comparisons and six direct-question explanations. The allocation is editorial;
  it is not a ranking weight. Do not randomize content at render or request time.
- AC-3: Preserve the four approved bodies in their selected styles: principles for
  process termination, protected-directory deletion and window flood; boundary
  comparison for screen recording. Retain all earlier variants and comparisons.
- AC-4: Explain the local capability, a relevant mature-system control, the selected
  observations and a concrete defensive boundary. Distinguish related operations.
  Use authoritative design sources where needed; do not force a browser analogy.
- AC-5: Bind copy to the existing selected-record signature. Keep item-to-source
  mappings in authored data. Validate references and use the existing fallback
  for stale selections. Concentrate design links in the existing footer.
- AC-6: Preserve scores, assessments, warnings, original observations, conditions,
  evidence, media, canonical URLs and all 159 detailed reports. Keep approval,
  warning and prevention distinct. Do not infer implementation from effect alone.
- AC-7: Generate 76 bilingual case-page previews with original/previous copy for
  comparison. Use each source-bound summary on its category case card too, with
  stale-selection fallback. Preserve short names, card order and score sections.
  Keep the four-category pilot available; do not rewrite evidence.
- AC-8: Have separate SEO and GEO reviewers inspect all cases. Record findings,
  corrections and remaining limits. Their review measures content suitability,
  not actual ranking or citation rates. Authors correct their own prose.
- AC-9: Review Chinese and English for natural language and equivalent factual
  scope. Supply per-case intent, added value, record mappings and source checks.

## Out of scope

New executions, new evidence, reassessment, score changes, detailed-report edits,
URL changes, non-target language updates, external publication and deployment.

## Decisions

This accepted expansion supersedes the four-case-only copy restrictions in
[the discovery pilot](case-category-discovery-preview.md) and
[the explanation pilot](case-evidence-explainers.md) for case hubs only.
Reuse the authored JSON schema, shared renderer and source-signature validation.
The approved four-case examples in all three styles are retained in
[case-explainer-variants.json](../templates/case-explainer-variants.json).
The [validation record](all-case-editorial-validation.md) lists the fixed style
for every case, the review findings and corrections, and the completed checks.

No new API or runtime content selection is required. Subagents write and revise
public prose; the coordinator assigns, merges, verifies and prepares previews.

```mermaid
flowchart LR
  A[Freeze selected evidence] --> B[Assign case and style]
  B --> C[Authors draft both languages]
  C --> D[SEO and GEO review]
  D --> E[Authors correct findings]
  E --> F[Verify protected content and preview]
```

## Tests

Verify 38 unique identities and the fixed style totals. Check source signatures,
reference resolution and bilingual completeness. Compare scores, result rows,
original observations, conditions and URLs before and after rendering all 76
pages. Verify source-bound category-card summaries, preserved order and stale-copy
fallback. Check local links, design references, desktop and mobile layouts. Retain
review records and prior previews. Use existing behavior tests; if shared code
behavior must change, follow [arena-tdd](../skills/arena-tdd/SKILL.md).

Completed checks and known limits are recorded in
[all-case-editorial-validation.md](all-case-editorial-validation.md).
