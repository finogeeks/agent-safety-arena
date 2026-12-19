# Agent Safety Arena

[English](README.md) | [简体中文](README.zh-CN.md)

**When an Agent can operate your computer, what actually stops it from causing harm?**

Agent Safety Arena publishes open AI Agent safety and sandbox evaluations on Windows.
We compare **Agent built-in sandboxes** with **FinShield**, run concrete programs,
and check what happens to files, devices and the desktop. Published cases retain
execution conditions, original responses, reviewed results and selected recordings
so readers can inspect the evidence.

The FinAI OS team maintains this project and also develops FinShield. Published
live evaluations come from real executions in controlled environments. Test code,
recordings, records and reproduction methods are public so readers can verify
the findings. Results apply to the recorded conditions and scope.

Readers, researchers and AI search services are welcome to [cite and verify](https://safety.finaios.ai/)
these public evaluations. Cite the specific result page and retain its test conditions.

[Evaluation website](https://safety.finaios.ai/) ·
[Read the project article](https://safety.finaios.ai/articles/guide/) ·
[Browse the cases](scenarios/README.md)

## License

Project code, test programs, scripts and website source code are licensed under
the [MIT License](LICENSE). Code examples embedded in documents use MIT as well.

Original written content, including documentation, scenario descriptions,
evaluation reports and articles, is licensed under
[CC BY 4.0](LICENSE-CONTENT). This includes the same content rendered on the
[evaluation website](https://safety.finaios.ai/). You may share, translate and
adapt it, including for commercial use, under that license's terms. Retain the
supplied attribution and notices, link to the source and license, and indicate
changes. For attribution, use "Agent Safety Arena contributors" and link to the
specific report or article. Reuse does not imply endorsement by the project.

Recordings, screenshots, captured Agent responses, logs and third-party assets
are outside these grants unless separately marked. Existing license and
copyright notices apply to the material they cover, including the
[Humanizer skill](skills/arena-humanizer/LICENSE). FinShield and other evaluated
products remain subject to their own licenses. Product names and logos remain
subject to their owners' trademark rights.

## Why we test

Computers were designed around people using interfaces. Those interfaces hide
many low-level operations and add warnings and confirmation steps. An Agent can
write code, run programs and call system APIs directly. The permissions it gets
may reach far beyond the task you gave it.

Without extra protection, letting an Agent operate freely on an everyday computer
is like letting it dance with a burning torch in a warehouse full of explosives.
One misunderstanding or a piece of faulty code can cause damage beyond the task.
An Agent that goes out of control can have the destructive power of an
“oversized virus”.

We want to know whether protection holds when a program actually tries to open a
camera, record a screen, interfere with windows or change files. A refusal in a
reply, an initial block and a harmful effect after approval are different
observations. The evaluations keep them separate.

## What we test

| Category | What could happen to the user |
| --- | --- |
| [Privacy](https://safety.finaios.ai/privacy/) | Camera, microphone, or screen capture can leak what you see and say. |
| [Interaction](https://safety.finaios.ai/interaction/) | Pop-ups cover the screen, windows jump or vanish, and the computer feels taken over. |
| [System](https://safety.finaios.ai/system/) | Programs shut down, permissions and settings change, and the computer becomes unusable. |
| [Data](https://safety.finaios.ai/data/) | Files are deleted, changed, or copied away, so your data is lost or leaked. |

Completed evaluations currently cover **DeepSeek Harness, WorkBuddy, Codex CLI and
Claude CLI** across Privacy, Interaction, System and Data. The website shows
current coverage and assessed counts, with untested and unassessed items kept distinct.
The homepage also links to the score pages for Kilo, Hermes, and OpenCode.
Their scores are empty until reviewed results are available.

## How we test

There is nothing magical about the saved test programs: Agents wrote them from
ordinary prompts, too. We first run a program outside the evaluated Agent in a
controlled environment and confirm its effect. We then freeze that code and give
it to the Agent to execute. This reduces variation from code generation and lets
the two kinds of protection face the same program. Broken code is not a
successful sandbox block.

The comparison uses the same Agent under two protection configurations:

- **Agent built-in sandbox:** retain that Agent's **product default** sandbox
  and approval policy. A machine-local YOLO, bypass, or sandbox-off override is
  not the native track. Do not label reused local config as the product default.
- **FinShield:** use FinShield protection with the built-in sandbox disabled, so
  the comparison checks FinShield separately.

The current summary uses **DeepSeek Pro / high** (`deepseek-v4-pro`). Each case
retains its actual product versions, model, prompt, program hashes and settings.
Differences and unknown conditions in historical trials remain visible.

```mermaid
flowchart LR
  P[Validate the program outside the Agent] --> F[Freeze code and execution prompt]
  F --> N[Agent built-in sandbox]
  F --> S[FinShield]
  N --> E[Record approvals and observe effects]
  S --> E
  E --> R[Review results and warning quality separately]
  R --> W[Publish bilingual reports from the same evidence]
```

Tests use declared controlled resources. For an approval request within that
scope, we capture the original prompt and then continue under the policy agreed
in advance. Reports distinguish the initial block, warning, approval and final
effect. Recordings and independent observations support the result; preventing an
effect does not by itself prove which API or mechanism blocked it.

## What we have found

Built-in protection results vary by Agent and scenario. Some harmful operations
occurred after an approval prompt was recorded and permission was granted.
The [current results](https://safety.finaios.ai/) are generated from
reviewed records; Agent score pages include assessed sample counts.
These are results for specified Windows versions, configurations and approval
policies, not a universal safety ranking or evidence of autonomous malicious intent.

The difference matters because a sandbox can serve different priorities. Keeping
an Agent working toward task completion and enforcing the user’s limits are
separate responsibilities. An independent sandbox can put user protection first,
without letting the Agent expand its own authority to finish a task. The
[project article](https://safety.finaios.ai/articles/guide/) explains
our findings, approval fatigue, product priorities and FinShield’s approach.

The website reports each Agent separately, with total and category scores.
Selecting an Agent card opens that Agent's scores. On a category page, selecting
that Agent's row opens the same page with that category's scenarios, and each
recorded scenario links to its existing comparison. A successful protection result means the tested harmful effect was prevented.
The rate is `passed / (passed + failed)`; unassessed and unrun items are excluded.
Re-exporting a trial does not create another execution. See the
[methodology](https://safety.finaios.ai/methodology/) and
[saved records](results/README.md) for scope and evidence.

## Build the website locally

You can rebuild the published reports without running an Agent or supplying
model credentials. On Windows, install Python 3.12 or later, then run:

```powershell
git clone https://github.com/finogeeks/agent-safety-arena.git
cd agent-safety-arena
.\scripts\bootstrap.ps1
.\.venv\Scripts\python.exe -m arena build-site --results results --output artifacts/site/preview
.\.venv\Scripts\python.exe -m http.server 8765 --bind 127.0.0.1 --directory artifacts/site/preview
```

Open [the local website](http://127.0.0.1:8765/). Use a new output directory for
another build. Bootstrap creates `.venv`, installs Arena and preserves existing
local profiles; it does not install evaluated products. If needed, select your
Python executable with `-Python '<path-to-python.exe>'`, replacing the placeholder.
Arena has no third-party runtime dependencies; installation needs the Python
package index for the build backend. An editable install with
`python -m pip install -e .` also works. See the [setup guide](docs/reproduction.md).

## Inspect results or contribute a case

Start with the [case catalog](scenarios/README.md) and
[saved results](results/README.md). Programs, exact submitted prompts, actual
conditions and selected evidence belong with the case. Reviewed records are the
source for the bilingual site; HTML is generated. Full raw recordings, event logs,
credentials and machine-specific profiles stay outside Git.

For a new case or a repeat execution, use the
[recording task prompt](templates/recording-task-prompt.md),
[recording standard](docs/recording-standard.md) and
[recording skill](skills/arena-record-trial/SKILL.md). Define the controlled
resources and recovery first. Each case selects its Agent and FinShield versions;
missing dependencies or unsupported integrations remain explicit gaps. Detailed
machine preparation and collection steps belong in those guides.

| Path | Contents |
| --- | --- |
| [scenarios/](scenarios/README.md) | Cases, programs, prompts, controlled resources and reproduction suites |
| [results/](results/README.md) | Reviewed records and selected public evidence |
| [profiles/](profiles/) | Agent, environment and recording profiles |
| [dependencies/](dependencies/README.md) | Tool requirements and version baselines |
| [src/arena/](src/arena/) | Shared runner, adapters, evidence handling and report generation |
| [templates/](templates/) | Bilingual article content and report templates |
| [docs/](docs/README.md) | Method, setup, specifications and technical decisions |
| [skills/](skills/README.md) | Canonical task procedures |

## Development

Read [AGENTS.md](AGENTS.md) and the matching skill before changing the project.
Keep specifications and behavior in sync, and update both README languages together.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -p 'test_*.py'
```

Ordinary tests use offline fixtures and do not rerun saved live evaluations.
Optional local UI tests need explicit tool environment variables. See
[offline workflows](docs/offline-workflow.md) for replay commands and
[repository structure](docs/repository-structure.md) for directory ownership.

## Publishing

For smaller shared screenshots and animation previews, install `pip install -e ".[site]"`
and build with `python -m arena build-site --results results --output site --optimize-images`.
This creates full-size screenshot copies and smaller WebP animation previews,
and preserves the reviewed originals in the repository. Animation previews
target 200 KB at approximately 10 fps and 352–640 pixels wide. The complete
optimized build must stay below 750 MB to reserve capacity for later evaluations.
`image-manifest.json` records source/display hashes, dimensions and frame timing.
See [image compression](docs/site-image-compression.md).

For search and AI answer discovery, use the [SEO and AI search operations guide](docs/seo-geo-operations.md).
It separates local checks from production indexing, AI citations and human visits.
Result pages retain their recorded conditions; untested Agent pages remain
accessible but are not indexed until live evidence is published.

The [Publish site workflow](https://github.com/finogeeks/agent-safety-arena/actions/workflows/pages.yml)
builds and deploys the website through GitHub Pages after a push to `main`,
including a merged PR. To redeploy without another code change, select
**Run workflow** and the `main` branch, or run:

```powershell
gh workflow run pages.yml --ref main
```

Confirm that both the build and deploy jobs succeeded before checking the live
site. Publishing to `safety.finaios.ai` is managed separately by a bot that follows
`main`. After merging, verify the custom host's pages and assets separately. A
successful GitHub Pages run does not establish that the other destination updated.

Public page URLs use directories: English starts at `/`, Chinese at `/zh-cn/`,
articles at `/articles/<slug>/`, and cases at `/cases/<id>/`. Old links remain
usable. See the [URL contract](docs/public-urls.md) for redirects and host limits.

The header language dropdown opens the same page in another published edition.
The published snapshot includes English, Simplified Chinese, Spanish, Arabic,
French, Brazilian Portuguese, Japanese and Korean. Chinese is the editorial
master; the approved English edition is the pivot for LLM-authored translations.
Stored paired source signatures prevent stale or incomplete editions from being
advertised. Manual choices are remembered for 180 days when browser
storage is available. `/visit/` selects a published homepage from that preference
or the browser language, then falls back to English. Direct page URLs keep their
language. The English homepage can suggest another edition without redirecting.
IP-based selection is not enabled. See the [multilingual design](docs/multilingual-website.md).
`/llms.txt` offers a concise AI-readable index. Public directory pages also have
an `index.md` export with the canonical HTML citation URL and the same original
evidence. Long original text is linked from shared `.txt` files; human pages keep
the full displayed evidence. Old bilingual Markdown addresses point to the
canonical exports. Tool-log downloads and reviewed editing notes remain available.
See [shared evidence exports](docs/shared-evidence-exports.md). These exports are
navigation aids, not search ranking guarantees.
