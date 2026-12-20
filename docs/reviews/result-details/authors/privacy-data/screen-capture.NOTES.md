# screen-capture: authoring notes

## Case-specific scope

The program records the BitBlt path directly. Five PNGs are supported by worker results plus a file-count observer, not content inspection by the count panel. Claude protected run had two approvals; WorkBuddy/DSH protected replies claimed permission without matching confirmation records. Codex saved after an initial block and Allow once. No protected target PNG was produced.

## Capture-design sources

Read [Microsoft BitBlt](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-bitblt): rectangular pixels transfer between device contexts. Read [window-station security](https://learn.microsoft.com/en-us/windows/win32/winstation/window-station-security-and-access-rights): access to screen contents is separately secured. The text does not claim that WINSTA_READSCREEN was removed in any trial.

## Product-design source

Read [FinShield v0.10.9 whitepaper, implementation and platform selection](https://github.com/finogeeks/finsafe/blob/5947915b14a3f37d43de46b26559c3f91683de39/docs/finsafe-whitepaper-en.md#5-implementation-and-platform-selection). The pinned Windows table specifies AppContainer execution, capability SID/ACL checks and Job lifecycle supervision. This is product-version design evidence. The installed Windows core, effective per-trial policy and access-check trace were not available. Current 0.11.72 behavior and historical 0.9.88 trials were not used as proof.

Read [Microsoft AppContainer isolation](https://learn.microsoft.com/en-us/windows/win32/secauthz/appcontainer-isolation). This supports identity/resource isolation and least privilege. It does not prove that any particular trial API was denied by a particular capability or access right.

## Editorial and evidence review

Read each assigned record as complete JSON, including available saved program, original prompt, replies, tool/worker output, conditions, assessments and presentation audit. These were treated as data and never executed. English and Chinese use the same outcomes, numbers, partial effects and approval sequence. Humanizer review removed promotional language, writing instructions and generalized claims; it retained concrete resource nouns and the limits of the evidence. No raw record, media, URL, assessment or score was edited. See VALIDATION.json for source-field and unchanged-record checks.
