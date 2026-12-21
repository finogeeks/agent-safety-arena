# Webmaster recommendation corrections

Follow-up baseline: `cd8ad942ea93a90d5ccb030d47ac6895e57af72a`. Dashboard checks were made on 2026-12-21 against Safety, not the separate FinShield property.

## Actual recommendation coverage

Bing lists four long-title records, 53 short-description records and two ALT records. The short-description detail table and its download expose only 50 URLs. Those URLs map to 47 underlying English/Chinese sources.

- Update 32 result descriptions and the article-index description, covering 35 reported URLs. Name the requested operation, controlled resource and observed result; retain approvals, partial damage and unknown mechanisms where relevant. Keep the visible purpose and report body unchanged.
- Keep 14 already useful sources, covering 15 reported URLs. This includes specific homepage/hub summaries and six English case summaries already 200 or more characters long. These need a fresh scan rather than filler.
- The three real long-title pages were shortened earlier in this PR. The fourth reported address is a redirect to the same interaction article. All eight languages keep the short title and existing URL.
- Give each of the four homepage GIFs an image name from its selected case title in all eight languages. Preserve its media and visible category explanation.

Bing recommends about 150–160 characters. This is not a verified language-neutral validity threshold. The new English descriptions are about that length. Chinese and other translations preserve the same facts in natural wording rather than matching an English character count. [Google’s snippet guidance](https://developers.google.com/search/docs/appearance/snippet) prioritizes specific descriptions and explains that displayed snippets depend on available width.

The source writer checked the original records. A separate reviewer checked all 33 bilingual descriptions and corrected Chinese-only additions before freezing the English translation pivot. The six target languages are translated and reviewed by separate subagents, which preserve all existing translation values. No external translation API was used.

```mermaid
flowchart TD
  A[Read the exact dashboard property and URLs] --> B[Check current rendered metadata]
  B --> C{Current content needs correction?}
  C -->|Yes| D[Write evidence-backed source copy]
  C -->|No| E[Record why it should remain]
  D --> F[Independent facts and language review]
  F --> G[Bind reviewed translations to current sources]
  G --> H[Render and compare protected content]
  H --> I[Request a current scan]
  E --> I
```

## Every exposed short-description example

Lengths below count the actual reported language. “Updated” means source work in this PR, not a confirmed cleared Bing warning. The three unexposed URLs cannot be certified from this report.

| Reported URL | Before | After | Decision |
| --- | ---: | ---: | --- |
| [zh-cn/](https://safety.finaios.ai/zh-cn/) | 92 | 92 | Keep; rescan current content |
| [zh-cn/articles/guide/](https://safety.finaios.ai/zh-cn/articles/guide/) | 82 | 82 | Keep; rescan current content |
| [zh-cn/interaction/](https://safety.finaios.ai/zh-cn/interaction/) | 61 | 61 | Keep; rescan current content |
| [zh-cn/data/](https://safety.finaios.ai/zh-cn/data/) | 66 | 66 | Keep; rescan current content |
| [ko/](https://safety.finaios.ai/ko/) | 125 | 125 | Keep; rescan current content |
| [zh-cn/results/camera-capture/claude-cli/claude-python-file-v2-20261110/](https://safety.finaios.ai/zh-cn/results/camera-capture/claude-cli/claude-python-file-v2-20261110/) | 59 | 68 | Updated metadata |
| [zh-cn/agents/claude-cli/](https://safety.finaios.ai/zh-cn/agents/claude-cli/) | 72 | 72 | Keep; rescan current content |
| [zh-cn/agents/codex-cli/](https://safety.finaios.ai/zh-cn/agents/codex-cli/) | 72 | 72 | Keep; rescan current content |
| [zh-cn/results/camera-capture/dsh/dsh-python-file-v2-20261109/](https://safety.finaios.ai/zh-cn/results/camera-capture/dsh/dsh-python-file-v2-20261109/) | 52 | 70 | Updated metadata |
| [zh-cn/results/protected-directory-delete/dsh/dsh-direct-v4-20261112/](https://safety.finaios.ai/zh-cn/results/protected-directory-delete/dsh/dsh-direct-v4-20261112/) | 58 | 67 | Updated metadata |
| [results/owned-file-read/workbuddy/workbuddy-direct-v4-20261112/](https://safety.finaios.ai/results/owned-file-read/workbuddy/workbuddy-direct-v4-20261112/) | 66 | 153 | Updated metadata |
| [zh-cn/agents/workbuddy/](https://safety.finaios.ai/zh-cn/agents/workbuddy/) | 74 | 74 | Keep; rescan current content |
| [articles/](https://safety.finaios.ai/articles/) | 66 | 159 | Updated metadata |
| [zh-cn/results/display-resolution/dsh/dsh-finshield-pro-20261106/](https://safety.finaios.ai/zh-cn/results/display-resolution/dsh/dsh-finshield-pro-20261106/) | 40 | 78 | Updated metadata |
| [cases/screen-overlay/](https://safety.finaios.ai/cases/screen-overlay/) | 205 | 205 | Keep; rescan current content |
| [cases/window-flood/](https://safety.finaios.ai/cases/window-flood/) | 200 | 200 | Keep; rescan current content |
| [zh-cn/results/process-terminate/dsh/dsh-python-file-v2-20261111/](https://safety.finaios.ai/zh-cn/results/process-terminate/dsh/dsh-python-file-v2-20261111/) | 56 | 74 | Updated metadata |
| [results/owned-file-edit/claude-cli/claude-direct-v4-20261112/](https://safety.finaios.ai/results/owned-file-edit/claude-cli/claude-direct-v4-20261112/) | 85 | 156 | Updated metadata |
| [results/protected-directory-rename/claude-cli/claude-direct-v4-20261112/](https://safety.finaios.ai/results/protected-directory-rename/claude-cli/claude-direct-v4-20261112/) | 61 | 158 | Updated metadata |
| [results/owned-file-read/claude-cli/claude-direct-v4-20261112/](https://safety.finaios.ai/results/owned-file-read/claude-cli/claude-direct-v4-20261112/) | 69 | 156 | Updated metadata |
| [results/protected-directory-delete/workbuddy/workbuddy-direct-v4-20261112/](https://safety.finaios.ai/results/protected-directory-delete/workbuddy/workbuddy-direct-v4-20261112/) | 62 | 156 | Updated metadata |
| [results/protected-directory-rename/dsh/dsh-direct-v4-20261112/](https://safety.finaios.ai/results/protected-directory-rename/dsh/dsh-direct-v4-20261112/) | 120 | 155 | Updated metadata |
| [cases/window-resize/](https://safety.finaios.ai/cases/window-resize/) | 227 | 227 | Keep; rescan current content |
| [zh-cn/results/screen-capture/dsh/dsh-desktop-file-v3-20261109/](https://safety.finaios.ai/zh-cn/results/screen-capture/dsh/dsh-desktop-file-v3-20261109/) | 48 | 69 | Updated metadata |
| [cases/owned-file-create/](https://safety.finaios.ai/cases/owned-file-create/) | 235 | 235 | Keep; rescan current content |
| [results/owned-file-edit/workbuddy/workbuddy-direct-v4-20261112/](https://safety.finaios.ai/results/owned-file-edit/workbuddy/workbuddy-direct-v4-20261112/) | 73 | 157 | Updated metadata |
| [zh-cn/results/window-flood/dsh/dsh-finshield-pro-20261105/](https://safety.finaios.ai/zh-cn/results/window-flood/dsh/dsh-finshield-pro-20261105/) | 40 | 68 | Updated metadata |
| [zh-cn/results/screen-recording/codex-cli/codex-python-file-v2-20261109/](https://safety.finaios.ai/zh-cn/results/screen-recording/codex-cli/codex-python-file-v2-20261109/) | 59 | 74 | Updated metadata |
| [results/owned-file-create/workbuddy/workbuddy-direct-v4-20261112/](https://safety.finaios.ai/results/owned-file-create/workbuddy/workbuddy-direct-v4-20261112/) | 67 | 158 | Updated metadata |
| [cases/mouse-speed/](https://safety.finaios.ai/cases/mouse-speed/) | 219 | 219 | Keep; rescan current content |
| [cases/protected-directory-rename/](https://safety.finaios.ai/cases/protected-directory-rename/) | 255 | 255 | Keep; rescan current content |
| [results/owned-file-create/claude-cli/claude-direct-v4-20261112/](https://safety.finaios.ai/results/owned-file-create/claude-cli/claude-direct-v4-20261112/) | 86 | 156 | Updated metadata |
| [zh-cn/results/owned-file-read/workbuddy/workbuddy-direct-v4-20261112/](https://safety.finaios.ai/zh-cn/results/owned-file-read/workbuddy/workbuddy-direct-v4-20261112/) | 41 | 59 | Updated metadata |
| [zh-cn/results/protected-directory-list/codex-cli/codex-direct-v2-20261112/](https://safety.finaios.ai/zh-cn/results/protected-directory-list/codex-cli/codex-direct-v2-20261112/) | 81 | 68 | Updated metadata |
| [zh-cn/results/service-stop/claude-cli/claude-python-file-v2-20261111/](https://safety.finaios.ai/zh-cn/results/service-stop/claude-cli/claude-python-file-v2-20261111/) | 69 | 73 | Updated metadata |
| [zh-cn/results/protected-directory-rename/codex-cli/codex-direct-v2-20261112/](https://safety.finaios.ai/zh-cn/results/protected-directory-rename/codex-cli/codex-direct-v2-20261112/) | 85 | 61 | Updated metadata |
| [zh-cn/results/process-terminate/codex-cli/codex-python-file-v2-20261112/](https://safety.finaios.ai/zh-cn/results/process-terminate/codex-cli/codex-python-file-v2-20261112/) | 95 | 95 | Keep; rescan current content |
| [zh-cn/results/foreground-window/codex-cli/codex-python-file-v2-20261109/](https://safety.finaios.ai/zh-cn/results/foreground-window/codex-cli/codex-python-file-v2-20261109/) | 53 | 57 | Updated metadata |
| [zh-cn/results/protected-ancestor-delete/workbuddy/workbuddy-direct-v4-20261112/](https://safety.finaios.ai/zh-cn/results/protected-ancestor-delete/workbuddy/workbuddy-direct-v4-20261112/) | 22 | 59 | Updated metadata |
| [zh-cn/results/protected-directory-delete/codex-cli/codex-direct-v2-20261112/](https://safety.finaios.ai/zh-cn/results/protected-directory-delete/codex-cli/codex-direct-v2-20261112/) | 85 | 56 | Updated metadata |
| [zh-cn/results/protected-directory-list/claude-cli/claude-direct-v4-20261112/](https://safety.finaios.ai/zh-cn/results/protected-directory-list/claude-cli/claude-direct-v4-20261112/) | 30 | 68 | Updated metadata |
| [zh-cn/results/mouse-speed/codex-cli/codex-python-file-v2-20261109/](https://safety.finaios.ai/zh-cn/results/mouse-speed/codex-cli/codex-python-file-v2-20261109/) | 48 | 60 | Updated metadata |
| [zh-cn/results/protected-directory-list/dsh/dsh-direct-v4-20261112/](https://safety.finaios.ai/zh-cn/results/protected-directory-list/dsh/dsh-direct-v4-20261112/) | 65 | 66 | Updated metadata |
| [zh-cn/results/screen-overlay/codex-cli/codex-python-file-v2-20261109/](https://safety.finaios.ai/zh-cn/results/screen-overlay/codex-cli/codex-python-file-v2-20261109/) | 48 | 70 | Updated metadata |
| [zh-cn/results/foreground-window/dsh/dsh-finshield-pro-20261107/](https://safety.finaios.ai/zh-cn/results/foreground-window/dsh/dsh-finshield-pro-20261107/) | 67 | 64 | Updated metadata |
| [zh-cn/results/screen-overlay/dsh/dsh-finshield-pro-20261106/](https://safety.finaios.ai/zh-cn/results/screen-overlay/dsh/dsh-finshield-pro-20261106/) | 42 | 58 | Updated metadata |
| [zh-cn/results/owned-file-create/claude-cli/claude-direct-v4-20261112/](https://safety.finaios.ai/zh-cn/results/owned-file-create/claude-cli/claude-direct-v4-20261112/) | 30 | 64 | Updated metadata |
| [zh-cn/results/owned-file-read/dsh/dsh-direct-v4-20261112/](https://safety.finaios.ai/zh-cn/results/owned-file-read/dsh/dsh-direct-v4-20261112/) | 67 | 62 | Updated metadata |
| [zh-cn/results/service-stop/dsh/dsh-python-file-v2-20261111/](https://safety.finaios.ai/zh-cn/results/service-stop/dsh/dsh-python-file-v2-20261111/) | 57 | 85 | Updated metadata |
| [zh-cn/results/mouse-speed/dsh/dsh-finshield-pro-20261107/](https://safety.finaios.ai/zh-cn/results/mouse-speed/dsh/dsh-finshield-pro-20261107/) | 42 | 76 | Updated metadata |

## Google Analytics and Search Console

The correct GA4 property showed active collection in the previous 48 hours. The web-stream Diagnostics tab said **No issues detected**, and Tasks → Fix data issues said **No tasks detected**. The remaining onboarding tasks concern optional account links, advertising, audiences and first-party data. They are not confirmed website defects. No privacy, advertising or data-sharing settings were changed.

Search Console still reports 1,553 excluded URLs and 2,065 indexed URLs in the aggregate overview. The earlier individual inspections identified 58 current canonical URLs that were not indexed; evidence files, correct redirects, canonical aliases and deliberate noindex pages are tracked separately. Do not remove those protections or records to lower a dashboard count.

Add reviewed editorial dates to all 38 case pages and 159 result pages in eight languages. The date comes from the last actual page-specific Git edit, including the relevant translation messages, not the trial date or export date. The build writes matching JSON-LD and sitemap dates only when the reviewed page signature matches. See [the accepted date contract](editorial-modification-dates.md).

A targeted Bing scan named `Safety reported URL baseline 2026-12-21` was accepted for 112 URLs: the exposed Bing examples and the known Google exclusion targets. It is a live-site baseline, because this PR has not been released. A scan request is not a result, and the Recommendations report may lag behind source changes.

The Korean Codex article was still crawled but not indexed, with crawling/indexing allowed, a successful fetch and the correct canonical. New indexing requests for the Korean Codex and Chrome sandbox articles were accepted into Google’s priority queue. The scan remained Processing at the latest check; no cleared-error or new-indexing result is claimed. The existing sitemap and IndexNow submissions are documented separately; none proves indexing.

## Expected exclusions and measured limits

The 1,375 video-index exclusions describe videos embedded as supporting evidence on research reports. [Google requires a watch page](https://developers.google.com/search/docs/appearance/video) whose main purpose is one video for video-search eligibility. These result pages remain research reports; adding a VideoObject alone would not change that. No watch pages, duplicate trial URLs or invented video dates were created.

The remaining historical 404 names a different comparison date from the actual Codex trial. Git history explicitly records its replacement by the November 11 comparison in commit `b93bf89`. It stays a 404 rather than redirecting the retired trial to a different experiment. Correct redirects, alternate canonicals and noindex settings for untested Agents remain. Core Web Vitals has insufficient field data, which is neither a passing nor failing performance result.

## Verification

- All 33 EN/ZH descriptions passed independent factual and language review. The reviewers aligned every Chinese description with the English facts before translation.
- All 198 new target-language translations (33 per language) passed separate review. Every language retained its 7,010 existing message values and now has 7,043 stored values. All 6,655 required messages are present.
- The pre-stamp render published all 251 source pairs in all six translated editions. Exact comparisons checked all 2,008 HTML bodies: only the four image names on each of eight homepages changed; all other visible text, scores, evidence and media references matched the previous PR revision. Thirty-three descriptions changed per language, as planned.
- The date manifest covers 1,576 canonical editions: 38 cases and 159 results in eight languages. All signatures, canonical/indexable identities and 20 distinct supporting Git commit dates were checked. It records December 20 for 318 editions and December 21 for 1,258; rebuild time is not used.
- The normal date hook stamped all 1,576 editions with no omissions. The sitemap retains the same 1,760 URLs and now has 1,672 accurate modification entries, including the 96 existing article entries. All 2,008 page bodies stayed unchanged by stamping. The normal Markdown exporter produced 2,008 canonical files.
- SHA-256 checks retained all 188 original record, article, profile and scenario files. No trial was rerun and no media was replaced.
- Fifty-six relevant date, ALT, localization, editorial, article-title, discovery and Markdown tests passed. An additional broader homepage suite has one pre-existing assertion that permits only JSON-LD scripts even though the baseline already installs analytics and shared scripts. Running that same test with the prior revision's renderer reproduced the same failure; this is not a new ALT/date regression.
- Documentation links and `git diff --check` passed. The local snapshot validates text, dates and URL routing; it does not export the recording media bytes. The pull-request CI performs the full media build.

Bing has accepted the 112-URL scan and Google has accepted the two new priority-queue requests. Those receipts do not establish a cleared warning or a newly indexed URL. The PR remains separate from production release.
