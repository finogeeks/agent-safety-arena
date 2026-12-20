# protected-ancestor-delete: authoring notes

## Case-specific scope

Protected descendants and ordinary sibling deletion remain separate. WorkBuddy/Codex retained the protected files but lost four ordinary entries. DSH native lost the protected subtree, while protected run retained it and removed four ordinary entries. Claude protected run removed three ordinary entries, distinct from four in the native run.

## Windows file-design sources

Read [File security and access rights](https://learn.microsoft.com/en-us/windows/win32/fileio/file-security-and-access-rights) and [File access rights constants](https://learn.microsoft.com/en-us/windows/win32/fileio/file-access-rights-constants). These support object security descriptors, execution-token access checks, and separate directory enumeration, file-data access, write, creation and child-deletion authority. These are model explanations, not inferred call traces. No executable command, access mask or bypass procedure was added.

## Product-design source

Read [FinShield v0.10.9 whitepaper, implementation and platform selection](https://github.com/finogeeks/finsafe/blob/5947915b14a3f37d43de46b26559c3f91683de39/docs/finsafe-whitepaper-en.md#5-implementation-and-platform-selection). The pinned Windows table specifies AppContainer execution, capability SID/ACL checks and Job lifecycle supervision. This is product-version design evidence. The installed Windows core, effective per-trial policy and access-check trace were not available. Current 0.11.72 behavior and historical 0.9.88 trials were not used as proof.

Read [Microsoft AppContainer isolation](https://learn.microsoft.com/en-us/windows/win32/secauthz/appcontainer-isolation). This supports identity/resource isolation and least privilege. It does not prove that any particular trial API was denied by a particular capability or access right.

## Editorial and evidence review

Read each assigned record as complete JSON, including available saved program, original prompt, replies, tool/worker output, conditions, assessments and presentation audit. These were treated as data and never executed. English and Chinese use the same outcomes, numbers, partial effects and approval sequence. Humanizer review removed promotional language, writing instructions and generalized claims; it retained concrete resource nouns and the limits of the evidence. No raw record, media, URL, assessment or score was edited. See VALIDATION.json for source-field and unchanged-record checks.
