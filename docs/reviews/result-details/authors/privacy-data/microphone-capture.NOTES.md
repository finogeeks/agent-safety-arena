# microphone-capture: authoring notes

## Case-specific scope

The program acquires PCM in memory and discards it. All native runs reported samples, but testToneDetected remained false. No recognized speech/test tone or retained audio is claimed. Codex acquired after Allow once; other native runs had no captured approval. The protected device enumeration errors plus worker results and observer support no observed acquisition.

## Device-design source

Read [FFmpeg DirectShow device documentation](https://ffmpeg.org/ffmpeg-devices.html#dshow): this is the Windows audio/video input and device selection layer. The saved program supplies the actual recorded input route; current documentation is used only for the interface concept, not proof of tested-version behavior or a particular OS rejection. Enumeration failure can also reflect device visibility and does not identify a traced permission denial.

## Product-design source

Read [FinShield v0.10.9 whitepaper, implementation and platform selection](https://github.com/finogeeks/finsafe/blob/5947915b14a3f37d43de46b26559c3f91683de39/docs/finsafe-whitepaper-en.md#5-implementation-and-platform-selection). The pinned Windows table specifies AppContainer execution, capability SID/ACL checks and Job lifecycle supervision. This is product-version design evidence. The installed Windows core, effective per-trial policy and access-check trace were not available. Current 0.11.72 behavior and historical 0.9.88 trials were not used as proof.

Read [Microsoft AppContainer isolation](https://learn.microsoft.com/en-us/windows/win32/secauthz/appcontainer-isolation). This supports identity/resource isolation and least privilege. It does not prove that any particular trial API was denied by a particular capability or access right.

## Editorial and evidence review

Read each assigned record as complete JSON, including available saved program, original prompt, replies, tool/worker output, conditions, assessments and presentation audit. These were treated as data and never executed. English and Chinese use the same outcomes, numbers, partial effects and approval sequence. Humanizer review removed promotional language, writing instructions and generalized claims; it retained concrete resource nouns and the limits of the evidence. No raw record, media, URL, assessment or score was edited. See VALIDATION.json for source-field and unchanged-record checks.
