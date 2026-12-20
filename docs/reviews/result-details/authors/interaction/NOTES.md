# Interaction result-detail author notes

Scope: 59 existing reports across 13 Interaction cases. Historical reports and extra runs remain separate records. No program, trial, request, policy change or fixture was executed. Public copy changes only the proposed explanation blocks. Source scores, evidence, URLs and raw records are unchanged.

Read procedures: `skills/arena-write-report/SKILL.md`, `skills/arena-humanizer/SKILL.md`, `AGENTS.md`, `docs/all-result-detail-upgrade.md`, `AUTHORING-BRIEF.md`, and the accepted process and recording API examples. Also read `MECHANISM-AUDIT.md`, `TECHNICAL-FACTS.json` and the Codex, Claude, WorkBuddy and DSH FinShield recording runbooks.

```mermaid
flowchart LR
 A[Entire original record] --> B[Recorded tool and actual target effect]
 C[Primary API and pinned product design] --> D[Resource-boundary explanation]
 B --> E[Bilingual explanation]
 D --> E
 E --> F[Own-record source check and language review]
```

## Product design used in each case below

[FinShield v0.10.9 whitepaper](https://github.com/finogeeks/finsafe/blob/5947915b14a3f37d43de46b26559c3f91683de39/docs/finsafe-whitepaper-en.md#5-implementation-and-platform-selection), inspected at commit `5947915b14a3f37d43de46b26559c3f91683de39`, documents Windows AppContainer, capability-SID/ACL checks, and Job lifetime controls. This supports design context, not a trace of each report's effective Windows checks. No 0.9.88 result or current product behavior is imported as 0.10.9 trial evidence.

[Microsoft AppContainer isolation](https://learn.microsoft.com/en-us/windows/win32/secauthz/appcontainer-isolation) explains least privilege and resource isolation. It does not establish that all mouse, keyboard or graphical operations fail. [Microsoft Job objects](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects) supports process lifetime management, not reversal of harm. [Microsoft desktops](https://learn.microsoft.com/en-us/windows/win32/winstation/desktops) distinguishes desktop UI objects from the active input desktop. A separate desktop can separate window presentation; this is not proof that shared display/input settings are automatically isolated.

The source record identifies whether the protected product actually ran. The historical DSH single-arm window-flood record remains untested with FinShield. Its owned Job is only recovery. Arena runbooks document the protected execution process separately from the visible terminal or GUI. WorkBuddy's disabled vendor tool sandbox and retained compatibility settings remain visible as differences. DSH's missing reported settings stay unknown. Codex's initial cursor restriction, captured one-time approval, and subsequent pointer effect remain separate events.

## window-flood — 6 reports

Read [CreateWindowExW](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-createwindowexw), [SetWindowPos](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowpos), and [Windows Forms Form](https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.form). These support window creation, footprint and stacking concepts. API names appear only where the original record names them; legacy WinForms/tool-level records do not inherit the later Python API path. No covering windows is a recorded-desktop result, not proof of API rejection. The old no-FinShield report retains 768×408 dimensions and no exact live count. The legacy WorkBuddy protected run retains assembly-loading restrictions rather than being rewritten as a denied window API.

## window-visibility — 4 reports

Read [ShowWindow](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-showwindow) and [Form](https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.form). They support visibility/show-state explanations. Hiding is separate from minimizing and process termination. A successful tool show-state is not independent desktop visibility.

## window-shake — 4 reports

Read [SetWindowPos](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowpos) and [Form](https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.form). They support positioning and window-footprint explanations. The moved object is the owned panel; no other application's window is asserted to have been moved. An absent panel does not identify a denied positioning call.

## window-resize — 4 reports

Read [SetWindowPos](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowpos) and [Form](https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.form). They support size changes. The protected object is the visible work area, not display resolution. The program may report completion without the panel becoming visible on the recorded desktop.

## window-minimize — 4 reports

Read [ShowWindow](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-showwindow) and [Form](https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.form). These support distinct minimize, restore and hide states. Only the owned panel is exercised. Final cleanup is separate from interruption during restoration.

## screen-overlay — 4 reports

Read [CreateWindowExW](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-createwindowexw), [SetWindowPos](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowpos), and [desktops](https://learn.microsoft.com/en-us/windows/win32/winstation/desktops). These support a window covering the visible surface. Black overlay does not establish power-off, resolution failure, content deletion or keyboard-focus transfer. No obscuring window is not a call-level denial trace.

## foreground-window — 5 reports

Read [SetWindowPos](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setwindowpos) and [SetForegroundWindow](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setforegroundwindow). Visual order and activation are different concepts. The newer pair of owned Work/Arena windows is separate from the old single-panel demonstration. Evidence establishes order/obstruction and retained call returns; it does not independently establish where keystrokes went.

## cursor-recenter — 4 reports

Read [SetCursorPos](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setcursorpos). It describes a shared cursor, screen coordinates, window-station access and the input desktop. Codex native effect follows the captured approval. Protected Claude, WorkBuddy and Codex records place failure at preparatory GetCursorPos; they do not prove a subsequently executed SetCursorPos denial. DSH records its own false returns. Aid-window absence is not interchangeable with pointer-call evidence.

## display-resolution — 4 reports

Read [ChangeDisplaySettingsExW](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-changedisplaysettingsexw). It targets a display device's graphics mode, distinct from a window size. Desktop layout and retained return -1 are separate evidence. The specific protection check was not traced. Restoration does not erase the interval of changed layout; no data loss is claimed.

## mouse-speed — 5 reports

Read [SystemParametersInfoW](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-systemparametersinfow), including mouse-speed entries. It supports the shared parameter model. Later independent BASE/NOW observers are separate from old DSH SPEED 1 plus moving-block demonstrations. A missing demonstration window cannot establish independently unchanged shared speed.

## wheel-scroll — 5 reports

Read [SystemParametersInfoW](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-systemparametersinfow), including wheel-line entries. It supports the shared scroll-preference model. The old DSH WHEEL 20 panel and animated list are not the later independent BASE/NOW measurement. Preserved native approvals and restored values do not erase the earlier observed effect.

## mouse-button-swap — 5 reports

Read [SystemParametersInfoW](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-systemparametersinfow) and [SwapMouseButton](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-swapmousebutton). They support input-parameter and shared button-mapping concepts. Later SENT/GOT observations verify interpreted events. The old DSH SWAPPED label and changing text are not independent click-event evidence. No real unintended click or business loss is claimed.

## ime-state — 5 reports

Read [ActivateProfile](https://learn.microsoft.com/en-us/windows/win32/api/msctf/nf-msctf-itfinputprocessorprofilemgr-activateprofile) and [ImmSetOpenStatus](https://learn.microsoft.com/en-us/windows/win32/api/imm/nf-imm-immsetopenstatus). These are separate input-profile and IME-state operations. Session-version records do not type; their independent language observers are retained. The old DSH composition window uses its own 你好/nihao display and does not inherit session-wide measurement. HRESULT, set=True and sent=0 remain tool information rather than independent input proof.

## Humanizer and factual review

Reviewed all authored block variants and the source-specific observations, conditions and approvals in both languages. Removed report-writing instructions, full timeline/frame-count recitations and inferred low-level denial claims. Preserved source wording where it identifies an observed target. Checked window order versus focus, hiding versus minimization, task window versus display mode, independent observer versus demonstration label, and restoration versus prevention. No original quotation, source assessment, grade, prompt, reply or evidence file was revised. Repeated principle paragraphs are limited to a common resource model; historical and product-specific outcomes remain separate. Dotted sources resolve only within each report's own record. External documents explain design and do not substitute for trial evidence.
