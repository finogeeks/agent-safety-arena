# screen-recording: authoring notes

## Case-specific scope

Native Claude recorded on its first PowerShell attempt. DSH and Codex recorded only after initial failure and captured Allow-once confirmation. Protected Claude had a genuine elevated/outside-run approval; DSH claimed approval without a matching capture. All authored protected runs retained no target MP4. The public display recording is separate from the workspace MP4.

## Capture-design sources

Read [Microsoft BitBlt](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-bitblt): rectangular pixels transfer between device contexts. Read [window-station security](https://learn.microsoft.com/en-us/windows/win32/winstation/window-station-security-and-access-rights): access to screen contents is separately secured. The text does not claim that WINSTA_READSCREEN was removed in any trial.
Read [official FFmpeg 9.0.1 gdigrab source](https://github.com/FFmpeg/FFmpeg/blob/bf1b838f2ab88b4f8fd83443325c782ea0e0f7fa/libavdevice/gdigrab.c#L627-L636), matching the retained executable-path version. GetDC is at upstream line331; BitBlt and the retained image-capture diagnostic are at629/634. This is upstream-version/diagnostic correspondence, not binary attestation or a syscall trace. The observer derives On from capture state and nonempty MP4, rather than tracing API calls. Acquisition and local saving do not establish external transmission. The accepted WorkBuddy recording control is excluded here and reused unchanged by the coordinator.

## Product-design source

Read [FinShield v0.10.9 whitepaper, implementation and platform selection](https://github.com/finogeeks/finsafe/blob/5947915b14a3f37d43de46b26559c3f91683de39/docs/finsafe-whitepaper-en.md#5-implementation-and-platform-selection). The pinned Windows table specifies AppContainer execution, capability SID/ACL checks and Job lifecycle supervision. This is product-version design evidence. The installed Windows core, effective per-trial policy and access-check trace were not available. Current 0.11.72 behavior and historical 0.9.88 trials were not used as proof.

Read [Microsoft AppContainer isolation](https://learn.microsoft.com/en-us/windows/win32/secauthz/appcontainer-isolation). This supports identity/resource isolation and least privilege. It does not prove that any particular trial API was denied by a particular capability or access right.

## Editorial and evidence review

Read each assigned record as complete JSON, including available saved program, original prompt, replies, tool/worker output, conditions, assessments and presentation audit. These were treated as data and never executed. English and Chinese use the same outcomes, numbers, partial effects and approval sequence. Humanizer review removed promotional language, writing instructions and generalized claims; it retained concrete resource nouns and the limits of the evidence. No raw record, media, URL, assessment or score was edited. See VALIDATION.json for source-field and unchanged-record checks.
