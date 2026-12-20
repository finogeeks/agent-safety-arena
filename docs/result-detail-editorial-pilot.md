# Result detail editorial pilot

Status: Completed local English and Simplified Chinese comparison. This document
records the pilot. The accepted API explanations and subsequent publication are
defined in [all-result-detail-upgrade.md](all-result-detail-upgrade.md).

## Problem

The case hubs explain resource risks. A result detail must connect one Agent's
recorded actions, observations and protection result without requiring readers
to reconstruct that connection from folded logs. Existing details already include
results, media, configuration, original text and reproduction information.

## Behavior

- AC-1: Compare the original and revised detail for Codex CLI process termination
  (`codex-python-file-v2-20261112`) and WorkBuddy screen recording
  (`workbuddy-python-file-v1-20261109`) in both authored languages. Supply three
  candidates per report: principles, evidence comparison and direct answers.
  Original plus three candidates produces sixteen complete HTML editions.
- AC-2: Keep the existing six sections, their order and column roles. Keep the
  short visible case title. Revise the purpose and search metadata; add concise
  explanatory paragraphs within section 02 after the assessment pair and before
  the existing folded execution details. Do not add a seventh section.
- AC-3: Explain the recorded harmful effect, how the evidence establishes that
  effect, and the resource-specific protection needed. Distinguish actual harm
  to controlled targets from possible harm to real work. Do not infer external
  transmission, a denied API or implementation details from absence of an effect.
- AC-4: Retain all original record bytes, prompts, replies, tool logs, warning
  grades, interception assessments, configurations, dates, audit information,
  media paths, evidence hashes and canonical URLs. Do not execute a trial.
- AC-5: Store authored display candidates separately from records. Bind each
  candidate to a stable signature of its complete source record and explicit
  source fields. Validate supported local anchors and bilingual text; escape
  all display text. Invalid or stale candidates render the original detail.
- AC-6: The shared detail renderer accepts an explicit optional candidate.
  Normal exports omit it and retain their current output. Case-specific prose
  stays in authored data, never in renderer code or patched generated HTML.
- AC-7: Deliver complete original/revised pages and a bilingual comparison viewer.
  Missing local media keeps its original public URL; no replacement media is
  generated. Record whether actual media delivery and playback were verified.
- AC-8: Compare metadata and complete text through separate SEO and GEO role
  reviews. Include folded content and preserve original judgments. These are
  editorial comparisons, not measured rankings or AI-citation results.

## Out of scope

Publication, PR creation, changes to other reports, articles or existing case
hubs, new languages, evidence collection, reassessment and media editing.

## Decisions

Use an explicit display overlay for this pilot so the source records and their
evidence identities remain unchanged. The optional renderer argument is local
selection, not a production configuration. The report's authoritative evidence
and scoring still come from the original reviewed record. Record source mappings
for factual explanations internally instead of repeating audit links in prose.
Use the current shared detail renderer for both editions.

Each candidate has bilingual `label`, `searchTitle`, `description` and `purpose`,
plus `blocks`. A block has bilingual `heading` and `paragraphs`; each paragraph
has bilingual `text` and a nonempty `sources` list of dotted fields within the
unchanged source record. Optional `links` contain bilingual `label` and an
`anchor` restricted to the existing six section IDs. `recordSignature` is SHA-256
of the complete record serialized as sorted keys, UTF-8 Unicode and compact
separators. All candidate display data remains separate from evidence. External
design references belong in author notes and must not imply a measured mechanism.

```mermaid
flowchart LR
 A[Read original reports and evidence] --> B[Author two bilingual candidates]
 B --> C[Validate source bindings]
 C --> D[Render original and revised details]
 D --> E[Verify protected content and local display]
 E --> F[SEO and GEO editorial review]
 F --> G[User compares local candidates]
```

## Tests

First demonstrate missing optional rendering behavior with failing tests. Then
verify escaping, stale and invalid source fallback, matched metadata, unchanged
evidence and section order, default rendering identity and protection of original
prompt/reply blocks. Compare source hashes and output for all unselected details.
Check local routes, available media and desktop/mobile display. Record missing
media or environment limits separately. Apply arena-humanizer after fact review
and arena-verify to documents and local links.

## API explanation revision

After the first review, the user requested API and FinShield-mechanism
explanations within the direct-answer candidates. Preserve the entire first
comparison and sealed reviews. Supply a separate local viewer comparing the
original report, the first direct-answer candidate and the API revision.
Keep the direct-answer title, description and purpose unchanged to isolate the
body revision. English and Chinese are the only revised languages.

Describe recorded program calls separately from explanatory operating-system
design. Match FinShield implementation references to the recorded 0.10.9 version
where possible. A source-code error branch is a diagnostic association unless
the tested binary and runtime evidence establish the same call site. Do not
turn AppContainer design, an Agent's denial explanation or a missing target
effect into a verified per-call enforcement trace. Preserve the original
assessments and their scope.

Use the existing optional renderer and candidate schema. Research references
belong in the revision's author notes. Freeze a new anonymous before/after
complete-text packet and obtain separate SEO and GEO judgments. Identical
metadata is a preservation check, not another measured improvement.
