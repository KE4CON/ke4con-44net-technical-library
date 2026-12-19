# KE4CON Engineering Standard — Essentials

*Version 1.5.0. The rules that apply in every session of every project. This file is what projects
import into CLAUDE.md; the full documents (same folder) give the reasons and details — read them when
the task calls for it.*

## Principles (full text: `PRINCIPLES.md`)
- **P1 Order of work — never redo completed work** ("Rule #1"). Set the order before multi-part work starts:
  most-constraining decisions first; freeze interfaces before building what meets at them; spokes before
  hubs; cheap before expensive, irreversible last; validate the premise before scaling on it. When new
  scope lands, re-sequence before resuming. In software: engine/API first, then screens, then polish, one
  piece per PR; never mix a refactor with a behavior change.
- **P2 Never guess.** Every byte, column, unit, default, value and path comes from the authoritative source —
  read the real page (render diagrams and tables, never a flat text dump) — and is then verified a second,
  independent way (two tools must agree). Where the source is silent, say so in a comment AND in the
  project's Unverified list. Community sources are labeled "community".
- **P3 Only claim what you can test.** Support claims cover only owned/tested hardware and platforms.
- **P4 Protect the user's data.** Back up before every write; lossless round-trips; the local record never
  depends on an integration; validation errors block saving, warnings never do.
- **P5 Honesty gate.** Keep Verified (with date, device, firmware, machine) and Unverified lists in CLAUDE.md.
  Unverified behavior is never presented as fact — in code, docs or UI.
- **P6 Fail safe.** Background and network code catch, record and surface errors; never throw into the main
  loop; never swallow silently; cancellation tokens everywhere; no sleeps.
- **P7 Keep the layers apart.** The UI never speaks the wire protocol or parses files; device I/O goes
  through a fakeable interface.
- **P8 Gated side effects.** Transmitting, writing to a device, sending, deleting: one explicit guarded
  path; test/exercise/replay modes can never do the real thing.
- **P9 Secure by default.** No secrets in source control; servers on LAN/VPN only, non-empty token, fail closed.
- **P10 Every bug gets a regression test** before moving on.
- **P11 Trust evidence, not memory.** Build and test before changing anything. Check status claims against the
  code and `git log`. After a large write, check size/line count and read both ends.
- **P12 Record decisions** with findings, choice and what would reopen them. Before recommending anything,
  review the entire available conversation chain, prior advice, corrections, current files, shared decisions
  and purchase status. Flag missing history and ask if it matters. Correct errors explicitly. Revisit a
  choice only on new evidence or owner direction. Explain the old choice, evidence, comparison and impact.
  Keep the choice until the owner approves a change, then update the shared record.
- **P13 One source of truth** per generated file, declared in a manifest; never hand-edit generated output;
  regenerate in the same commit as the edit; a CI drift guard (date stamps masked) enforces it.
- **P14 Ask before redesigning**; build phases in order; the backlog is not a plan.
- **P15 Lean dependencies** — list a package in CLAUDE.md before adding it; prefer managed/cross-platform; keep CVE pins.
- **P16 Respect others' work** — no copyrighted product photos, no redistributing manufacturer data, license-check borrowed code.

- **P17 Emergency operations** — Claude and Codex must design for muscle memory under stress.
  Keep routine actions consistent. Guide setup and recovery with safe, editable defaults on Windows,
  macOS and Linux. Require no commands, programming or operating system expertise. Preserve offline
  work and safety gates. Test without a manual and record gaps in the shared handoff.

## Quality gates (full text: `QA.md`)
- Every PR: zero warnings and all tests green on Windows, macOS and Linux; docs drift guard passes. Never
  skip/disable a test, push an empty commit, or reopen a PR to get green — fix the root cause.
- Verify a finding before fixing it; say plainly what a pass did NOT cover.
- Tables from PDFs: render or crop them, extract with two tools that must agree, check structural invariants.
- Real hardware: test every "undo" command on the device; map every port of a multi-port device; quote replies verbatim.
- Timing/socket/background-loop tests go in the non-parallel `SerialIo` collection; generous timeouts or
  polling; inject a fake reply only after the request is seen.
- Audits use named methods M0–M12 (`QA.md`); before a release run M0 → M1 → M8 → M10 + the hardware checklist.
- New test procedure, audit method or hard-won rule? Use it in the project, list it under "Candidates for
  the standard" in the findings ledger, then promote it by PR to the standard (`ADOPTION.md`, "How the
  standard grows"): next M-number / P-number, minor version bump.

## Audit trail (full text: `AUDIT-TRAIL.md`) — updated in the same PR as the work
1. `docs/CHANGELOG.md` — dated diary, newest first, what changed for the user and why, with the PR number.
2. `docs/internal/audit/FINDINGS.md` — every audit/test session and each finding's status (☑ ◐ ☐ ⏸); each ☑ names its test.
3. CLAUDE.md Verified / Unverified lists — move lines only with evidence; quote real device replies.
4. CLAUDE.md decision records and phase status (`COMPLETE <date> (<n> tests)` only with docs updated);
   update the status in the same PR that changes it — a stale status is a bug.
5. Commits: summary line + what and why; read back against `git diff --cached --stat`. PRs: Summary ·
   What changed · Testing · Not covered. Merge commits; delete merged branches; never force-push `main`.

## Workflow (full text: `WORKFLOW.md`)
- Session start: read CLAUDE.md → build → test → confirm the phase and layer → check open PRs/branches.
- Branch from latest `main`; draft PR; CI green on the current head; merge; pull `main` on every computer.
- One open PR per repository at a time (they all touch the changelog); repositories allow merge commits only
  and delete merged branches automatically.
- A behavior change updates the user manual, the test checklist and the changelog in the same PR.
- Docs: edit `docs/<guide>/chapters/*.json`, rebuild with `python docs/build_all.py` (template in
  `templates/`); `--check` is the CI drift guard; PDFs on Windows with Word.
- Tools must work on Windows and Mac: no hard-coded OS paths (detect OS → usual locations → `PATH` →
  env override); per-computer Python venv with its setup line written down; say if tested on one only.
- Each computer: run `scripts/setup-computer.*` once; its start-up hook keeps the standard current.
- Offer to adopt the standard only in a real project (a git repository with code or documents) — never in an
  empty, scratch or test folder, a home folder or downloads; never adopt without asking.
- Hardware sessions: copy the device data first; record device/firmware/OS; capture replies verbatim.

## Documentation (full text: `DOCUMENTATION.md`)
Write for a non-technical reader who copies literally: plain words, every click and what they will see,
an "In a nutshell" first, acronyms spelled out, no literal placeholders, troubleshooting at the end of
every chapter, American spelling. Acronyms are re-defined in every chapter and highlighted, as are math
symbols and internal reference codes. House style = **Look B** (Segoe UI, navy `#1F3A5F`, gold `#D9A521`):
copy the model `style.py`, never retype or reconstruct it; final files are built on Windows. Chapters are grouped by subject with gap numbering. Public manuals are also published as one always-current
web page (`templates/build_reader.py` + `pages.yml`; PDFs as an optional download; Help → User Manual
(online) in the program); a private project's manuals are never published. **Every program with a window
has a visible Help menu (or Help ▾ button) with User Manual (online), What's new and About, and a test
that fails the build if it goes missing.** Guide pictures are listed in a shot list (AUTO / LIVE / PHOTO);
one command retakes every AUTO picture from the real program, and a PR that changes a window retakes its
pictures. Three guides
per project (Installation, User Manual, Programming), as .docx + printable .pdf, in the standard `docs/` layout.

## Distribution (full text: `DISTRIBUTION.md`)
Windows and macOS releases are signed (Azure Trusted Signing; Developer ID + notarization) — signing is
set up; never infer "unsigned" from a guard in a workflow. Signing secrets live in account-level settings
and on the owner's computers only — never in a repository or in this standard.

## C# / .NET / Avalonia projects (full text: `STACK-DOTNET.md`)
.NET 10 LTS and Avalonia 12.x (DECIDED; do not change without new evidence). Nullable on, async + cancellation
tokens, events marshalled with `Dispatcher.UIThread`, records for immutable data, named constants. Never
Avalonia's `CheckBox` → `ToggleButton` with all three style selectors (`:checked`, `:pointerover`,
`:checked:pointerover`), its own text converter, and `IsChecked` `Mode=OneWay` when a command sets it.
`ItemsControl` over `DataGrid`; `UniformGrid` for even spacing; `MultiBinding` for per-row lookups.
Platform-specific services only through their factory — grep every construction site and run the real
app on the other platform. Settings windows load-then-modify. Pin `SQLitePCLRaw.lib.e_sqlite3` ≥ 3.50.3.
