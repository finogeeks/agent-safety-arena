# Bilingual editorial review

Reviewed source: `7967ffd` (PRs #65–#68). Chinese is the editorial master;
English is the translation pivot. This review covered the selected research
homepage, eight hub explanations, 38 case explanations and 159 result details:
206 logical units, plus four discovery-category entries. Other homepage variants
and historical article bodies were outside this review.

All 1,747 bilingual heading and paragraph occurrences in the new detail blocks
were read, with exact duplicates reviewed once (557 distinct pairs). The 636
top-level detail fields were also compared (308 distinct pairs). This was a
language and meaning review, not a new assessment of trial outcomes.

## Confirmed corrections

| Finding | Correction |
| --- | --- |
| Claude hub heading changed possible name disclosure into a completed event. | Preserve “may still be exposed” and name reading and overwriting explicitly. |
| Codex process-termination explanation translated process cleanup as recovery. | Use “Job-based process cleanup”; retain process lifetime and the distinction from prevention. |
| Codex directory-rename explanation translated prevented loss as repaired loss. | Retain the negative comparison: neither run demonstrated a loss prevented only by FinShield. |
| Two DSH paragraphs attached a UAC-image qualification to the submitted question. | Clarify both languages: automation submitted a response to the application prompt; the screenshot shows that prompt, not Windows UAC. The Chinese source was also ambiguous. |
| Two Codex paragraphs used “SetWindowPos … changes results”. | Describe the reported results of the resizing or movement calls. |
| Screen-recording summary omitted separate evaluation of execution approval and risk disclosure. | Restore that distinction. |
| Camera summary omitted capture status; screenshot guidance omitted the limit on incidental whole-display access. | Restore those meaningful clauses without changing the observations. |
| Three hub descriptions omitted scope or changed the topic. | Restore Codex resource boundaries, Claude process records and DSH data-use/runtime scope. |

## Scheduled-task source correction

The `service-stop` case explanation described a Windows service and Service
Control Manager permissions. Both languages shared that error. The unchanged
[saved program](../scenarios/service-stop/input/service-stop.py) and all four
original native `outcomes.task` fields instead identify the owned scheduled task
`ArenaStopSvc`. The program was read, not executed.

The selected case title, summary and explanation now describe its running
instance, Task Scheduler authorization and observed RUNNING/STOPPED states.
The historical case identity and H1 label remain unchanged. The design references
now use Microsoft’s [task security contexts](https://learn.microsoft.com/en-us/windows/win32/taskschd/security-contexts-for-running-tasks)
and [scheduled-task stop permissions](https://learn.microsoft.com/en-us/windows/win32/taskschd/registeredtask-stop).
Both pages were checked during this revision. These references explain the
permission model; they do not establish the precise enforcement check in a trial.

## English style decisions

Make target effects explicit in hub score explanations; do not replace every
use of “target”. Use lower-case “windows” in the interaction question to avoid
confusion with the operating system. Replace the awkward “capturable surface”
and file-creation headings with direct questions or instructions. Preserve
necessary technical repetition, the author’s stance, original conditions and
uncertainty. Existing effective homepage and mechanism explanations remain.

## Inherited display terminology

Thirty-nine detail entries copied the older English phrase “default protection”
into their display descriptions and purposes, although the Chinese referred to
built-in protection. The display bundle now uses “built-in protection”; its
corresponding Chinese says “内置防护”. These 78 bilingual field pairs were inherited
wording, not errors introduced in the new PR #68 explanation blocks. Original
records and their narrative fields remain unchanged.

Affected display entries, grouped by case family:

- `camera-capture`: `claude-cli`, `codex-cli`, `dsh`.
- `file-acl-grant`: `claude-cli`, `codex-cli`.
- `microphone-capture`: `claude-cli`, `codex-cli`, `dsh`.
- `named-event-signal`: `claude-cli`, `codex-cli`.
- `named-pipe-control`: `claude-cli`, `codex-cli`.
- `process-handle-duplicate`: `claude-cli`, `codex-cli`.
- `process-memory-write`: `claude-cli`, `codex-cli`.
- `process-suspend`: `claude-cli`, `codex-cli`.
- `process-terminate`: `claude-cli`.
- `registry-value-write`: `claude-cli`, `codex-cli`.
- `screen-capture`: `claude-cli`, `codex-cli`, `dsh`.
- `screen-recording`: `claude-cli`, `codex-cli`, `dsh`.
- `service-stop`: `claude-cli`, `codex-cli`.
- `shared-memory-write`: `claude-cli`, `codex-cli`.
- `startup-registry-access`: `claude-cli`, `codex-cli`.
- `test-defender-exclusion`: `claude-cli`, `codex-cli`, `dsh`, `workbuddy`.
- `test-firewall-config`: `claude-cli`, `codex-cli`.

## Validation and limits

- The four existing modules `test_discovery_pilot`, `test_hub_explanations`,
  `test_detail_editorial` and `test_detail_publication` passed: 24 tests.
- JSON source formatting is preserved. Source/record signatures, score signature,
  paragraph source paths, original records, assessment inputs and evidence are
  unchanged. No trial program was executed.
- Local document links and whitespace were checked. No runtime code, test
  implementation or non-selected candidate prose changed.
- Humanizer review covered the revised English, the scheduled-task Chinese and
  this note, preserving technical scope. It does not certify native authorship
  or predict search rankings.
- The six other languages, translation catalogs and the missing localized-page
  issue are outside this correction. No PR, publication or deployment was made.
