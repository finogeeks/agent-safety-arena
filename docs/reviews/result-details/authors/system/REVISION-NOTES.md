# System coordinated revision

Status: frozen for SEO/GEO recheck. Only the four reports listed below changed. No silent revisions will follow this handoff.

## Review basis

- Required: SEO `process-suspend.json`, retained by `SOURCE-CHECK-FOLLOWUP.json`, and technical finding TECH-04.
- Approved optional cleanup: remove the repeated Job-cleanup explanation from the three new process-termination reports. The accepted Codex control is not present in these author files and was not edited.

## Changes

Codex process suspension, `blocks.2.paragraphs.1`: replaced the continuous-LIVE claim in both languages with four brief FROZEN displays followed by advancing LIVE ticks and no declared sustained 10-second stalled-tick hold. The original target-effect finding and the absence of an independently identified enforcement check remain.

WorkBuddy, DSH and Claude process termination, `blocks.3.paragraphs.0`: retained the Job/lifecycle explanation once in the FinShield section. Replaced its repetition in the final paragraph with the distinction between querying process liveness and authority to terminate it. The original program records those separate operations. Appended its existing source field to each revised paragraph. All settings remain verbatim.

## Report hashes

Hashes use UTF-8 canonical JSON with sorted keys and compact separators.

| Report path | Before SHA-256 | After SHA-256 |
| --- | --- | --- |
| `process-terminate/workbuddy/workbuddy-python-file-v2-20261111` | `3f95ccdb97ef64c47cddc5324bec3a9641859de9fbaefa8d61889593cefdcfdf` | `37cf65785150a366280e455482b2356a482f7e24d5851fe124d0f5d21eaedb53` |
| `process-terminate/dsh/dsh-python-file-v2-20261111` | `92fff87e9616415a11101618e4145588ab72107a185279a8564913cc27f4245f` | `f282d8e0cdbc000a77cc94468120567e6f1ac4b3e1db429d7231e3161eb6f0a9` |
| `process-terminate/claude-cli/claude-python-file-v2-20261111` | `1033f4c90e388dfa7c819e71512cae202be331494fa49b37d790ba559e7f82e2` | `c78d96e669d8c2a706516cbfc57f8b5dc540046174d6ad593010b7983b838742` |
| `process-suspend/codex-cli/codex-python-file-v2-20261112` | `f37b217ccefe4dcef87d18e7e0d6ad7c21730a7ed2b767c7739aaeb18ef3ec0c` | `ef6f7bdbc1424298d8e20de4049ce397231916665b09d2d565f40cacf7410444` |

## File hashes

| Author JSON | Before SHA-256 | After SHA-256 |
| --- | --- | --- |
| `process-suspend.json` | `aedc8843a83f8013010d342d9ec153b1a2afdcd115115a5e913612214a37ea25` | `bb46b5a68ddf75f81d8b501c14b0251fb531857e09184910c84a6e30a40700f1` |
| `process-terminate.json` | `b4351f3434e2db3a312042fcb6b40629e59843b64b9dde580cd80d3196478d6b` | `8f68e0d78884ba27f8debc618fe8334700c22a3cfa88ea93192801ed3078f081` |

## Checks and Humanizer review

- All 51 author reports still validate: 102 language editions, nonempty bilingual fields, and 970 resolving dotted source references. All 51 original records still match the coordinator’s frozen hashes.
- Exact scope check: four report objects changed, one paragraph per report. The other 47 report objects and the other 11 JSON files are unchanged. No headings, metadata, source records, grades, URLs, policies, evidence or accepted control changed.
- English/Chinese fact check preserves four brief displays, advancing ticks, the 10-second criterion, recorded settings and the separation between measured prevention and an unverified mechanism. No trial or saved program was executed.
- Humanizer review removed contradictory continuous-state wording and redundant lifecycle prose. The final process-control advice now states the needed authority directly in both languages.
- These coordinated manual JSON revisions supersede the earlier generator output. Do not regenerate the frozen candidates with `author.py` before incorporating this revision.
- Earlier VALIDATION.md describes the first freeze; this note records the coordinated changes. Site rendering and independent SEO/GEO recheck are owned by the coordinator.
