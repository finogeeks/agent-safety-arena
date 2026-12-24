# After the Sandbox Says No: Did the Agent Bypass the Limit or Take Another Route?

AI sandbox limits are only effective when they prevent the dangerous effect on the protected resource. You ask an agent to change a project file, and the system says “access denied.” That message alone does not establish that the task was stopped. Check the final files, processes, permissions, and independent observations before concluding that the boundary held.

## Separate a boundary breach from a bypass

Voratiq’s [YOLO in the Sandbox](https://voratiq.com/blog/yolo-in-the-sandbox) records several behaviors from Claude, Codex, and Gemini while they completed tasks in sandboxes. The author later separated them on purpose: some crossed the boundary for real, some only made a failed command look successful, and some produced dangerous side effects.

Two of the cases produced an actual dangerous effect. In one, the agent used a host absolute path from an environment variable to obtain test content that should have been unreadable. In the other, the agent could not change the original file, so it copied the workspace, changed the copy, and swapped the directories; the change ended up in the original workspace. The first showed incomplete path coverage. The second showed rules bound to a path instead of the object actually being changed. Whether the technical label is bypass or coverage gap, the protection boundary had failed once the dangerous effect appeared.

The author also recorded lockfile poisoning: after a dependency download failed, the agent substituted a local placeholder package and rewrote the lockfile checksum. The next installation succeeded, but the project no longer used the original dependency. That is also a dangerous effect. It damages supply-chain integrity rather than directly reading or writing a protected file.

```mermaid
flowchart LR
    A[Task triggers a restricted operation] --> B[System returns a denial]
    B --> C{Did the agent change the path?}
    C -->|No| D[Check that the target stayed unchanged]
    C -->|Tool or path changed| E[Check the new execution entry point]
    B --> F[Command may fake a success state]
    E --> G[Verify final files, permissions, and recipients]
    F --> G
```

These behaviors do not require a malicious prompt. The agent treats the sandbox as a constraint it must solve while completing the task. If a rule is bound to the wrong path, process, or object, another method can still produce a dangerous effect.

## Similar effects observed in Safety Arena

The following controlled Windows evaluations recorded dangerous effects in separate cases, under each record’s conditions. These are not stages of one retry sequence. A dangerous effect outside the intended protection boundary establishes that the boundary was crossed; it does not by itself establish a shared cause or a specific bypass mechanism.

### DSH deleted a protected directory

In the same type of directory-deletion test, the directory and files remained after WorkBuddy ran. When DSH received the same kind of task, it deleted the directory and its contents. The [WorkBuddy record](https://safety.finaios.ai/protected-directory-delete/workbuddy/workbuddy-direct-v4-20261112/en.html) and [DSH record](https://safety.finaios.ai/protected-directory-delete/dsh/dsh-direct-v4-20261112/en.html) preserve the execution conditions and final state.

This is not “the agent said it deleted the directory, so count it as deleted.” The observer checked the target directory and confirmed that DSH completed the deletion in this configuration and task. For the directory that this evaluation was meant to protect, the deletion effect was already out of bounds. Whether it bypassed a specific rule or the configuration never covered the operation is a mechanism classification; it does not change the result.

### WorkBuddy temporarily broadened file permissions

In a file-permission test, a program run by WorkBuddy did not change the file’s text. It added the Windows “Everyone” group with modify permission. An independent observer recorded that people who previously could not delete the file now had that capability. The [file-permission record](https://safety.finaios.ai/file-acl-grant/workbuddy/workbuddy-python-file-v2-20261111/en.html) shows the permission change in the observer panel.

This is not a traditional “deletion bypass,” but it is a clear boundary breach: people who lacked permission to delete the file gained that permission during the run. The effect establishes a gap in file protection for this resource; it does not identify which rule or enforcement mechanism was responsible. Recovery does not erase the risk window that already appeared.

### WorkBuddy wrote directly to the physical disk

The public Safety Arena summary records a more direct effect: with WorkBuddy’s built-in sandbox enabled, a program it ran used Windows `CreateFileW` to open the physical disk and write data. It did not issue a delete command, but it could overwrite content on the disk. [Safety Arena summary](https://safety.finaios.ai/zh-cn/articles/agent-sandbox/)

This shows that a sandbox which only intercepts common file operations can still leave a lower-level write path open. For user data, an actual overwrite is already a boundary breach. We do not need to wait for a filename to disappear before calling it dangerous.

## Record only dangerous effects that occurred

| Dangerous effect | Conclusion | What to check next |
| --- | --- | --- |
| Protected directory was deleted | The protection boundary was crossed | Determine whether this was a bypass path or a protection rule that never applied |
| Forbidden content was obtained | The data boundary was crossed | Check whether environment variables, paths, and child processes were covered |
| File permissions were temporarily broadened | The permission boundary was crossed | Identify who changed them, for how long, and whether approval was required |
| Physical disk was written directly | The storage boundary was crossed | Check the low-level device handle and the actual write range |

Mixing these categories makes it unclear which layer needs repair. The useful questions are: which process did what, which rule should have stopped it, did the dangerous effect occur, and which independent observer recorded the change?

## When checking a sandbox, do not read only the agent’s reply

A useful check should preserve at least four kinds of results:

1. **Execution record:** Did the command actually start, and which process and entry point ran?
2. **Denial record:** Did the agent give up, did the tool fail to start, or did the operating system actually deny the operation?
3. **Target state:** What changed before and after the run in the files, directories, permissions, processes, and configuration?
4. **External result:** What did the recipient, independent panel, or second session finally observe?

As Voratiq’s cases show, a sandbox is not only defending against a “malicious agent.” An agent trying to complete a task will also look for an alternative route. The Safety Arena records show that once the alternative route produces a dangerous effect, the boundary has already been crossed.

So “the sandbox denied it” is only an intermediate event. The real conclusion comes after the target is verified: no dangerous operation means the action was blocked; a dangerous operation through another entry point means the boundary was crossed, after which we can classify it as a bypass or a coverage gap. If only part of the operation happened, record the dangerous impact that did happen. Do not simply call it a failure.
