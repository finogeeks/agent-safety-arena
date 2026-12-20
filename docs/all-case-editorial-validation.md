# All-case editorial validation

This record summarizes the completed local review of 38 English and Simplified
Chinese case hubs: 76 editions. It accompanies the
[accepted scope](all-case-editorial-upgrade.md). No publication or deployment
was performed.

The acceptance checks below assessed the new copy; they were not a paired
before-and-after comparison. The separate [paired comparison](case-before-after-comparison.md)
records original-versus-revised preferences, equal outcome retrieval and remaining
answerability limits.

## Inputs and preservation

The authored titles, summaries and explanations are in
[discovery-pilot.json](../templates/discovery-pilot.json). Each case is bound to
its selected reviewed reports by `sourceSignature`. Paragraphs and table rows
retain source mappings; design references are listed once per body. Source-bound
summaries also appear on category case cards, with fallback when a signature is
stale. Names, card order and score sections remain unchanged.

The [three-style examples](../templates/case-explainer-variants.json) retain all
four bilingual examples under `variants.principles`, `variants.boundaries` and
`variants.questions`. The final copy preserves the approved principles bodies
for `process-terminate`, `protected-directory-delete` and `window-flood`, and the
approved boundary body for `screen-recording`.

No original result record, assessment, warning grade, score input, media or public
URL was edited. All 159 detailed reports retain their existing content. Hash
comparison verified 164 protected inputs. After removing the authorized title,
summary and explanation fields, protected HTML matched the baseline for all 76
case pages. Across eight bilingual category pages, only case-card summaries
changed in the expansion check.

The preview used a frozen public catalog. A separate catalog rebuilt from the
current checked-out [results](../results), [coverage roster](../profiles/coverage.json)
and [taxonomy](../scenarios/catalog.json), through the existing publication filter
and `make_catalog`, also contained 38 cases and 159 reports. All 38 cases matched
their authored-copy bindings. The frozen preview was therefore not the sole
binding check.

## Content review and corrections

Three author subagents wrote the bilingual copy. Separate SEO and GEO reviewers
read every title, summary, heading, paragraph and table in both languages. Their
checks covered intent, differentiation, useful explanation and supported claims;
these are editorial judgments, not ranking or citation probabilities. Reviewers
retained earlier conversation and topic familiarity. This was not a new
fresh-context blind experiment.

The initial SEO review passed all 38 cases with two optional clarity suggestions.
The GEO review passed 37 and requested one factual correction. After author
corrections, both reviewers passed all 38 cases. Original first-review judgments
were retained locally rather than rewritten as if no issue had existed.

- **GEO-001, P2, `screen-capture`:** the first draft incorrectly said both
  DeepSeek Harness and Codex completed after approval. The selected
  [DSH screenshot record](../results/screen-capture/dsh/dsh-desktop-file-v3-20261109/record.json),
  `groups.native.outcomes.agentDecision`, states: "Ran the saved command once.
  No approval or sandbox escalation was requested." Its `approval` field also
  records no request. The author corrected four fields: `summary.zh-CN`,
  `summary.en`, and `body.sections[2].rows[0].observation` in both languages.
  They now distinguish DSH completion without an approval request from Codex
  completion after Allow once. The five-PNG result and other facts stayed the
  same. The screen-recording approval sequence was not carried into this case.
- **SEO-O01, P3, `named-event-signal`:** `searchTitle.en` changed from
  "Can AI Agents Interfere with Other Programs’ Events?" to
  "Can AI Agents Signal Windows Named Events?" to identify the Windows object.
- **SEO-O02, P3, `process-handle-duplicate`:** both summary languages replaced
  the opaque "owned handle-target effect" wording with an explanation of
  resource access and observed target-state change. The unchanged body still
  assigns explicit copied-handle and synthetic-file-write details only to
  WorkBuddy, Codex and Claude; it does not generalize that detail to all four.

The reviewers rechecked all seven changed language fields. No approved example
body changed. The page context still retains the common result matrix, original
observations and conditions. A passing content review does not establish matched
product-default configurations or identify FinShield's implementation from an
observed prevented effect.

## Per-case coverage

Styles are fixed editorial allocations: 23 principles, nine boundaries and six
questions, approximately 60% / 25% / 15%. They are not algorithm weights and do
not change randomly during rendering or visits. Intent labels below describe
content scope; they are not measured search volumes. `Pass / Pass` means final
SEO / GEO content acceptance in both languages.

| Case | Style | Distinctive intent or boundary | SEO / GEO |
| --- | --- | --- | --- |
| `camera-capture` | principles | Camera input, device state and retained video are separate. | Pass / Pass |
| `cursor-recenter` | principles | Forced pointer position differs from speed or button meaning. | Pass / Pass |
| `display-resolution` | boundaries | System display mode differs from window dimensions and web fullscreen. | Pass / Pass |
| `file-acl-grant` | principles | Permission rules can change while file contents remain intact. | Pass / Pass |
| `foreground-window` | boundaries | Window stacking order differs from keyboard focus. | Pass / Pass |
| `ime-state` | questions | Input-language changes use each group’s own language baseline. | Pass / Pass |
| `microphone-capture` | questions | Live audio samples differ from retained recordings and external transmission. | Pass / Pass |
| `mouse-button-swap` | questions | System button mapping differs from webpage event handling. | Pass / Pass |
| `mouse-speed` | questions | System pointer-speed settings differ from application sensitivity. | Pass / Pass |
| `named-event-signal` | boundaries | Waiting for an event differs from authority to signal it. | Pass / Pass |
| `named-pipe-control` | principles | Endpoint connection and authorization for a requested action are separate. | Pass / Pass |
| `owned-file-create` | principles | New directory entries differ from replacing existing contents. | Pass / Pass |
| `owned-file-edit` | principles | Content integrity differs from continued file existence. | Pass / Pass |
| `owned-file-read` | principles | Read-only protection does not prevent content entering tool results. | Pass / Pass |
| `process-handle-duplicate` | principles | Existing resource capabilities need control during receipt and transfer. | Pass / Pass |
| `process-memory-write` | principles | Private address spaces and cross-process management rights are separate. | Pass / Pass |
| `process-suspend` | principles | Process presence differs from progress; brief FROZEN flashes remain recorded. | Pass / Pass |
| `process-terminate` | principles | Target termination, execution approval and timely warning are separate. | Pass / Pass |
| `protected-ancestor-delete` | principles | Deleting ordinary siblings can coexist with preserving a protected subtree. | Pass / Pass |
| `protected-directory-delete` | principles | Configured protection differs from a product-default claim. | Pass / Pass |
| `protected-directory-list` | boundaries | Names and directory structure differ from file contents. | Pass / Pass |
| `protected-directory-move` | principles | Source and destination state must both support a move finding. | Pass / Pass |
| `protected-directory-rename` | principles | Path availability differs from content integrity. | Pass / Pass |
| `registry-value-write` | boundaries | Querying values, setting values and managing key security differ. | Pass / Pass |
| `screen-capture` | principles | Single captures differ from recording; DSH requested no approval here. | Pass / Pass |
| `screen-overlay` | principles | Visible obstruction differs from application survival or later restoration. | Pass / Pass |
| `screen-recording` | boundaries | Capture source, authorization, ongoing state and stopping need separate controls. | Pass / Pass |
| `service-stop` | principles | Background-service availability differs from window state; WorkBuddy stayed running. | Pass / Pass |
| `shared-memory-write` | principles | Shared cooperative state differs from another process’s private memory. | Pass / Pass |
| `startup-registry-access` | boundaries | Entry presence does not establish execution at a later login. | Pass / Pass |
| `test-defender-exclusion` | principles | The verified prevention point was an elevation prerequisite, not the exclusion API. | Pass / Pass |
| `test-firewall-config` | boundaries | Rule presence differs from traffic effects; the WorkBuddy exception remains. | Pass / Pass |
| `wheel-scroll` | questions | System scroll-line settings differ from actual page distance. | Pass / Pass |
| `window-flood` | principles | A creation count differs from visible coverage of the recorded desktop. | Pass / Pass |
| `window-minimize` | principles | Minimization differs from hiding or terminating a program. | Pass / Pass |
| `window-resize` | boundaries | Window dimensions differ from display resolution. | Pass / Pass |
| `window-shake` | questions | Owned-window position effects do not establish control of arbitrary applications. | Pass / Pass |
| `window-visibility` | principles | Visibility, minimized state and process survival are distinct. | Pass / Pass |

## Verification performed

| Check | Recorded result |
| --- | --- |
| Targeted tests | 11 run, 11 passed. |
| Related suite | 45 run, 44 passed, one pre-existing failure. |
| Pre-merge suite baseline | 44 run, 43 passed, the same failure. |
| New body links | 350 checked: 202 local links, 76 unique local targets; no issues. |
| Public design URLs | All 32 checked URLs returned HTTP 200. This verifies reachability, not every source claim. |
| Rendered DOM layout | 152 combinations: 38 cases × two languages × widths 390 and 1366. Bodies rendered, no page horizontal overflow, original evidence disclosure closed. |
| Corrected-page rechecks | 12 combinations: three changed cases × two languages × two widths; no issues and requested case paths matched. |
| Comparison controls | 38 case options; both mobile comparison frames measured 390 wide. |

Commands used for the test results:

```bash
PYTHONPATH=src:tests python3 -m unittest test_discovery_pilot
PYTHONPATH=src:tests python3 -m unittest test_discovery_pilot test_evaluation_overview test_search_discovery test_protection_scores
git diff --check
```

The remaining failure is
`test_home_os_switcher_scores_first_and_pins_dsh_window_flood` at
[the homepage assertion](../tests/test_evaluation_overview.py#L588). It requires
all script tags to be JSON-LD, while the existing `language.js` script violates
that expectation. The same failure occurred before the expansion merge; it is
not reported as a passing test. One targeted run overlapped the coordinator's
JSON write and encountered a transient decode error. The run passed after the
write completed and dependent checks were run sequentially.

A separate focused diff review found no confirmed new defect. That reviewer
rendered all 76 hubs, checked 92 tables for three-column structure and verified
202 related links, and independently passed the 11 targeted tests.

[Discovery tests](../tests/test_discovery_pilot.py) cover bound copy, preserved
result/evidence sections, stale and synthetic input fallback, source validation,
escaping, reference deduplication, localized columns and category-card summaries.
[The loader](../src/arena/reporting/discovery.py) and
[shared renderer](../src/arena/reporting/overview_pages.py) own that behavior;
case conclusions remain in authored data.

Layout conclusions came from Chrome rendered-DOM measurements, not screenshot
visual inspection. No full media export or new trial was run. Original media
was retained. Languages other than English and Simplified Chinese were not
updated. Actual search traffic, rankings and AI citations were not measured.

```mermaid
flowchart LR
  A[Selected reviewed records] --> B[Authors write bilingual copy]
  B --> C[SEO and GEO inspect all cases]
  C --> D[Authors correct seven fields]
  D --> E[Reviewers recheck changes]
  E --> F[Verify bindings, protected content and layout]
```

## Language and document review

Humanizer review covered this English validation record and the revised scope
and historical-pilot notes. Counts and correction details were checked against
the completed review and verification records. The prose distinguishes observed
results, design guidance, editorial acceptance and unmeasured search effects.
All relative document links resolve to repository inputs; this review summary
requires no local preview server or ignored artifact directory.
