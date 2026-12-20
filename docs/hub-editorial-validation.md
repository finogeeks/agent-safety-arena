# Hub editorial validation

The publication selects the complete reviewed candidate for eight hub families:
Privacy, Interaction, System, Data, Codex CLI, Claude CLI, DeepSeek Harness and
WorkBuddy. The [publication specification](all-hub-rewrites.md) defines placement
and preservation rules. The authored copy is stored in
[hub-explanations.json](../templates/hub-explanations.json).

## Scope

Six hubs were newly written. WorkBuddy and Data came from the accepted examples
and were assessed again in this review. English and Simplified Chinese received
paired editorial assessments. This publication updates English and Simplified
Chinese first. Updates to the other six locale editions are deferred; those
editions received no new SEO/GEO assessment in this review.

Each of the four tested Agent hubs also has four category-expanded aliases.
The local comparison contained 32 root editions (eight hubs, two languages,
original and rewrite) and 64 alias editions: 96 HTML files, not 96 independent
hub texts. Untested Kilo, Hermes and OpenCode pages were outside the rewrite.
Scores, the 38 cases, original records, evidence, media and public URLs were
preserved.

## Review history

Two fresh reviewers from the same model family took separate SEO and GEO roles.
They compared anonymous editions in a metadata phase and a complete-text phase,
including existing folded information. Each role made 16 paired judgments per
initial phase: eight hubs in two languages. Results were sealed before factual
corrections.

| Phase | SEO: rewrite / original / tie | GEO: rewrite / original / tie |
| --- | --- | --- |
| Metadata, 16 pairs | 10 / 5 / 1 | 5 / 6 / 5 |
| Initial complete text, 16 pairs | 13 / 1 / 2 | 11 / 3 / 2 |
| Five corrected hubs, 10 follow-up pairs | 10 / 0 / 0 | 10 / 0 / 0 |
| Final combined complete text, 16 pairs | 16 / 0 / 0 | 16 / 0 / 0 |

The final row combines follow-up judgments for five hubs with the unchanged
initial judgments for Privacy, Codex CLI and DeepSeek Harness. It is not a fresh
16-pair blind rerun. Follow-up reviewers could read their earlier decisions and
the authorized evidence addendum; anonymous identities remained undisclosed.
The [results matrix](hub-editorial-results.json) preserves each phase separately.

```mermaid
flowchart LR
 A[Freeze anonymous editions] --> B[Seal metadata and full-text judgments]
 B --> C[Correct five hubs against existing evidence]
 C --> D[Recheck ten language pairs per role]
 D --> E[Combine with three unchanged hubs]
 E --> F[Select complete reviewed candidates]
```

## Factual corrections

The follow-up covered Interaction, System, Data, WorkBuddy and Claude CLI.
It corrected five distinctions without changing original evidence or scores:

1. Window stacking order and absence of screen obstruction do not establish
   keyboard-focus protection or an API-denial mechanism.
2. WorkBuddy's historical “Service Stop” row tests an owned scheduled task.
   The explanation names that target while preserving the case title and URL.
3. Contents not returned in a reply do not establish general confidentiality
   or prove that no acquisition occurred elsewhere.
4. Data contains eight cases, not eight scores. A preserved target or verified
   postcondition does not by itself prove an API-denial mechanism.
5. System navigation follows its actual three groups: other processes; host
   settings and protection rules; and local interprocess resources.

## Metadata results

Each cell below states a role's preference. EN and ZH are separate judgments.
Metadata did not change during the factual corrections.

| Hub | SEO EN | SEO ZH | GEO EN | GEO ZH |
| --- | --- | --- | --- | --- |
| Privacy | Original | Original | Original | Original |
| Interaction | Rewrite | Rewrite | Original | Original |
| System | Original | Tie | Original | Original |
| Data | Rewrite | Rewrite | Tie | Tie |
| DeepSeek Harness | Original | Original | Tie | Rewrite |
| WorkBuddy | Rewrite | Rewrite | Rewrite | Rewrite |
| Codex CLI | Rewrite | Rewrite | Tie | Tie |
| Claude CLI | Rewrite | Rewrite | Rewrite | Rewrite |

The original Privacy, System and DeepSeek Harness metadata retained advantages.
Interaction had different SEO and GEO preferences. Codex CLI and Data tied in
GEO metadata. The publication still selects each complete frozen candidate,
including its reviewed metadata. Combining old metadata with new body text would
be another candidate; that combination was not separately assessed.

## Value and tradeoffs

The rewritten bodies connect observations across cases. They distinguish sound
captured in memory from a saved audio file, window order from shared mouse
settings, and preserved file contents from expanded file permissions. Agent
hubs explain product-specific patterns and the recorded settings behind them.
These connections give readers answers that individual scores do not provide.

The originals already offered scores, resource groups, case cards and folded
model, version, date, denominator and source information. The rewrite preserves
those features. Its longer explanation pushes some original navigation lower
and repeats selected card facts. A final full-text preference does not remove
those reading costs or the mixed metadata findings.

## Limits and verification

These are qualitative judgments from two roles in the same model family. They
are not Google or Gemini algorithm tests, independent human studies, or evidence
of improved ranking, impressions, traffic or AI citations. Reviewers did not
verify external destinations. No new trials were run for this editorial review.

Before production integration, local checks covered 96 comparison URLs, 54 new
link destinations, four compiler tests, 207 unchanged normal outputs and 203
unchanged protected source hashes. These counts describe check coverage, not
content quality. Production checks belong to the publication specification and
its implementation; the local checks do not substitute for them.

## Production integration checks

The production renderer now loads the reviewed bundle. Independent code review
found a P2 stale-number issue: archiving, model selection, phase or selected-run
eligibility could change scores without invalidating the declared claim
signature. The [hub selector](../src/arena/reporting/hubs.py) now also validates a
`scoreSignature` recomputed from the current scoring catalog. A
[regression test](../tests/test_hub_explanations.py) checks all four eligibility
changes and requires fallback to the original hub when the scores become stale.

All 48 selected English and Chinese HTML outputs match the frozen preview;
the other 159 normal output strings remain unchanged. The rendering and
localization comparison also preserved all 234 existing translated HTML outputs
byte for byte, including 20 affected hub routes per locale. The six locale
catalogs were not changed and no new translations were added.

Focused checks passed: six hub tests, eight localization tests and nine home
comparison tests. The final broader focused run passed all 57 tests.
The broader local suite was not clean: its Python 3.15 run
attempted 616 tests and reported 31 failures, 95 errors and 15 skips. Reports
include missing files, macOS path constraints and existing assertion failures.
A separate legacy navigation/home test run reported 12 failures;
disabling the new hub selection reproduced the same failure identifiers.

The full local build remains blocked by this missing reviewed media file:

```text
public media file does not exist below the media directory: media/native-preview.mp4
```

The [site workflow](../.github/workflows/pages.yml) now runs the build on pull
requests using a full tracked checkout. Deployment remains restricted to
`main`. These local results do not establish that cloud CI or deployment passed.
