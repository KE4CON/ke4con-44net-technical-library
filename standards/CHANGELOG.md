# KE4CON Engineering Standard — Change Log

Every change to the standard, newest first. Each entry gives the version, the date, what changed and
why, and the pull request.

---

## 1.5.0 — 2026-12-19

- Add P17 for emergency operations. MC-200 Pro planning exposed the risk of asking operators to recall technical settings under stress. Claude and Codex share the same acceptance check. PR #15.

## 1.4.1 — 2026-12-14

### Clarify P12 before recommending a change (patch)

- In MeshCore Communications, advice assumed deferred parts were available and later replaced a
  selected part without explaining why. Clarify how Claude and Codex check the same decision record,
  flag gaps in history and explain any proposed change before the owner decides. PR #14.

## 1.4.0 — 2026-12-12

### One shared PDF maker; picture capture can never see the owner's data (minor — new templates and a rule)

- **New templates `templates/make_pdf.py` + `templates/word_pdf.ps1`** (DOCUMENTATION.md, "House doc
  pipeline"; README): the rule already said every guide is published as .docx and .pdf through
  `docs/docs_generators/make_pdf.py`, but that file lived only in SDS Studio, so other projects wrote their
  own (IcomRigControl's makes PDFs only on Windows with Word; OpenTrack's guides had none). The SDS Studio
  version — Word on Windows, LibreOffice elsewhere, Contents page filled in with real page numbers, the
  .docx never saved — is now the template, with its project names taken out. Owner rule: shared code
  lives in the standard as a template, never copied from one project into another.
- **DOCUMENTATION.md ("Screenshots") and STACK-DOTNET.md:** the capture command must run the program with
  the home and settings/data folders pointed at a throw-away folder, created first, and that folder as the
  current directory; on Windows and macOS, where that is not possible, it refuses. Found 2026-12-12 while
  scripting the SDS Studio and IcomRigControl pictures (each project's findings ledger, "Candidates for the
  standard"): one would have pictured the owner's own activity history, and the other wrote log files into
  the repository because .NET returns "" for a special folder that does not exist on Linux.

## 1.3.2 — 2026-12-12

### Guide pictures: a shot list, one command that retakes them, and retake-with-the-change (patch)

- **DOCUMENTATION.md ("Screenshots"), STACK-DOTNET.md, QA.md, ESSENTIALS:** pictures go stale when a window
  changes and nobody remembers which. Every picture is now a row in `docs/internal/screenshots/shotlist.json`
  (AUTO = the program on fixture data, made by a command; LIVE = needs real hardware; PHOTO = hardware or
  another program's window); one command, `python docs/screenshots/capture.py`, retakes every AUTO picture
  from the real program; a PR that changes a window retakes its pictures in the same PR; missing pictures
  show the house placeholder and are listed by the docs check, never blocking. STACK-DOTNET says how for
  Avalonia (a developer-only `--screenshot` switch, `RenderTargetBitmap`, Xvfb on Linux). Owner request,
  2026-12-12, after finding that one project's guide pictures were hand-kept and already out of date.

## 1.3.1 — 2026-12-12

### A visible Help menu in every program, with a test so it is never forgotten (patch — rule clarified)

- **DOCUMENTATION.md ("Manuals on the web"), ESSENTIALS, QA.md:** 1.3.0 asked for "Help → User Manual
  (online)" without saying where or what else. Now every program with a window has a visible **Help** menu
  (or a **Help ▾** button when there is no menu bar) with three entries in a fixed order — User Manual
  (online), What's new, About — the addresses as named constants, a private project pointing at its local
  manual instead, and a **Help menu test** in every program that fails the build if any of it goes missing
  (QA.md). The release checklist opens Help → User Manual and What's new. First done in SDS Studio
  (2026-12-12, its PR #9), at the owner's request that it be automatic "so that we don't forget it".

## 1.3.0 — 2026-12-12

### Manuals on the web; one PR at a time; settings folders per OS (minor — new rules and templates)

- **Manuals on the web** (DOCUMENTATION.md, new section; ESSENTIALS; WORKFLOW §5 manifest row): the guides
  run to hundreds of pages, so every project whose manuals are public also publishes them as one
  always-current web page on GitHub Pages, readable on a computer, phone or tablet, with the PDFs as an
  optional download. New templates: `templates/build_reader.py` (generalized from IcomRigControl's reader,
  which has run on Pages since 2026-12; it now finds every guide by itself — projects differ in how many
  guides they have — orders Installation, User Manual, Programming, other guides alphabetically, Change Log
  last, links each guide's PDF, and uses Look B) and `templates/pages.yml`. Checked on SDS Studio (3 guides,
  3 PDFs) and IcomRigControl (4 guides + Change Log, 5 PDFs), on desktop and phone widths. Programs with
  published manuals get Help → User Manual (online). Private-code projects with public manuals publish
  through a shared public manuals repository; private projects publish nothing.
- **One open PR per repository at a time; merge commits only; branches deleted automatically** (WORKFLOW §3,
  ESSENTIALS): four PRs opened together in IcomRigControl each conflicted as the previous one merged (the
  changelog, its Word file and the regenerated guides). The merge button had also drifted to "Squash" —
  GitHub remembers the last method used — so repositories now allow merge commits only, set for every
  repository with one PowerShell line (in WORKFLOW §3).
- **App-data folder per operating system** (STACK-DOTNET.md): `SpecialFolder.ApplicationData` is
  `~/Library/Application Support` on macOS, not `~/.config` (Microsoft Learn; found while moving
  IcomRigControl's settings, 2026-12-12). Plus owner-only `secrets.json` and the move-from-an-old-location
  pattern.
- **Project register** (ADOPTION.md): SDS Studio, AI-Server, HSEEP-Exercise-Planner and the new
  Kestrel-Transceiver are public; Kestrel-Archive (private) keeps the original history; EMS-Guidelines keeps
  private code with public manuals; IcomRigControl's adoption audit fixes are recorded.

## 1.2.2 — 2026-12-12

### Every project registered under the standard (patch — no rule changed)

- **Project register** (ADOPTION.md): the 13 remaining Full and Light projects are registered under the
  standard ("Pass 1" — each gets the `standards/` copy, the CLAUDE.md import, a changelog, a findings ledger
  and the weekly version check, in one pull request per project; no code or documents changed). Their
  adoption audits ("Pass 2") follow one project at a time, starting with IcomRigControl. New status key ◐.
- **`templates/CLAUDE-section.md`** now names `standards/DISTRIBUTION.md` (added in 1.1.0, missing from the
  template) and marks STACK-DOTNET.md as .NET-only.

## 1.2.1 — 2026-12-12

### Setup confirmed on both of the owner's computers; adoption offers only in real projects (patch)

- **Setup scripts confirmed on real machines** (WORKFLOW.md): the MacBook Pro (bash; the Claude desktop
  app then answered "1.2.0") and the Windows 11 laptop (Windows PowerShell 5.1 — the one version not
  tested before release; `settings.json` stayed valid with every earlier setting kept; Claude Code 2.1.332
  answered "v1.2.0" with no hook error).
- **Adopt only in a real project** (ESSENTIALS, ADOPTION.md, user template): the Mac check was run in a
  new empty folder, the session offered to adopt the standard there, and it turned the empty folder into
  a pretend project (deleted afterwards). The rule now says when not to offer; it is in ESSENTIALS so
  both computers receive it through their start-up hook — the user-level CLAUDE.md files on existing
  computers are not changed by the hook. The setup check is now run from the home folder.

## 1.2.0 — 2026-12-12

### The owner's Mac rules, the house visual style settled, and one setup script per computer (minor)

- **Build tools for every computer** (WORKFLOW.md §7, ESSENTIALS): no hard-coded Windows-only or Mac-only
  paths (detect the system → usual locations → `PATH` → environment override); a Python virtual
  environment per computer with its setup line written down; a tool tested on one computer is reported as
  that. From the user-level Claude file on Jim's Mac (written 2026-08-18).
- **House visual style decided: "Look B"** (DOCUMENTATION.md, new decision record and value table).
  The Mac also held a `document-standard` skill describing a navy-and-gold style measured in August from
  an APRS-Command manual. Measured again 2026-12-12 (raw Word XML, and independently with python-docx):
  APRS-Command has **two** looks — the skill had measured the *older* hand-made manual, now in its
  `docs/archive/` (Look A: Calibri, `#0F2A4A`), while its current published manuals, built by
  `docs/manual-build/style.py`, use Look B (Segoe UI, `#1F3A5F`, gold `#D9A521`). SDS Studio's
  `style.py` has exactly Look B's values. Jim chose Look B. Look A is retired; the skill is taken out of
  use by the setup script (moved, not deleted). Learned the hard way twice now: a style must be copied
  from its source file, not from a description or an older copy.
- **Every computer stays current automatically.** New `scripts/setup-computer.ps1` (Windows) and
  `scripts/setup-computer.sh` (macOS/Linux): download or update the standard, write the user-level
  CLAUDE.md if none imports the standard (old one backed up), add a Claude Code start-up hook that pulls
  the standard at the start of every session (settings backed up), and retire a Look A skill. Tested on
  temporary home folders here (bash; PowerShell 7.6): first run, second run (no changes), existing
  settings and hooks kept. Not yet run on Windows PowerShell 5.1 or on a real Mac.
- Template, README and ESSENTIALS updated; README's "still to fold in" note about the Mac is resolved.

## 1.1.2 — 2026-12-12

### Repository housekeeping (patch — no rule changed)

A Python cache file (`scripts/__pycache__/…pyc`), created when the 1.1.1 self-check imported the sync
script, was committed by mistake. Removed; `.gitignore` now excludes `__pycache__/` and `*.pyc`, and
`check_standard.py` no longer writes the cache at all.

`templates/user-CLAUDE.md`: the `~` import path is now confirmed to work on Windows (Windows 11,
Claude Code 2.1.332, 2026-12-12), and the setup check is a one-line `claude -p` command.

## 1.1.1 — 2026-12-12

### Sync script now copies DISTRIBUTION.md (patch: fix — no rule changed)

1.1.0 added DISTRIBUTION.md, but `scripts/sync_standard.py` has a fixed list of files and was not
updated, so projects syncing 1.1.0 did not get it (found on the first sync, SDS Studio, 2026-12-12).
Fixed, and `scripts/check_standard.py` now fails when any document of the standard is missing from the
sync script's list, so a new document can never be left behind again.

## 1.1.0 — 2026-12-12

### The owner's own standing rules folded in (minor: new rules and methods)

Jim's user-level Claude file on his Windows laptop held standing rules written between 2026-08-30 and
2026-12-11 that 1.0 did not have. They are now part of the standard, written for any project:

- **P1 rewritten — "Rule #1" is about the order of work**: *"I do not want to have to redo work we have
  already completed."* Most-constraining first, freeze interfaces, spokes before hubs, cheap before
  expensive and irreversible last, validate the premise, re-sequence when new scope lands. 1.0's
  "foundations first, one PR per piece" survives as the software case. Learned on **Kestrel** (a
  multi-board hardware project, 2026-08-31), where two hub boards' schematics and layouts were discarded.
  Confirmed by Jim 2026-12-12 — this settles the 1.0.0 "To confirm" note below.
- **P2 extended** — verify every value a second, independent way (two tools must agree, 2026-12-10); PDF
  tables are rendered or cropped, never read from a flat text dump; paths are confirmed to exist.
  QA.md gains "Grounding data from documents" (three controls) — from **IcomRigControl** and Jim's file.
- **P11** — status claims are checked against the code and `git log`; commit messages are read back.
- **P13 expanded** — declare a source-of-truth manifest, regenerate in the same commit as the edit, a CI
  drift guard with date stamps masked, set it up when the project is created, link instead of restating
  (Jim's file, 2026-12-06). New **`templates/build_all.py`** — a generic rebuild-everything script with
  `--check` (the drift guard), modeled on SDS Studio's.
- **AUDIT-TRAIL.md §6 — project status currency**: a status line is updated in the same PR that changes it.
- **DOCUMENTATION.md** — acronyms re-defined in every chapter and highlighted; math symbols and internal
  reference codes highlighted; chapters grouped by subject with gap numbering (standing rule
  2026-12-07); the standard `docs/` folder layout; a house style is copied from its source, never
  reconstructed from a description.
- **New DISTRIBUTION.md — code signing and distribution.** Corrects WORKFLOW.md: Windows (Azure Trusted
  Signing) and macOS (Developer ID + notarization) signing are both set up (confirmed 2026-12-11); a
  guard in a workflow does not mean "unsigned". Names and patterns only — the account, endpoint, profile
  and signer folder stay in each computer's private user-level file (new private section in
  `templates/user-CLAUDE.md`).

### Promoted from SDS Studio's findings ledger (its three "Candidates for the standard")

- QA.md "Testing against real hardware": **test every "undo" command on the device** (a resume command
  did not release a hold, 2026-11-29); **map every port of a multi-port device** (a second USB port was a
  helper processor, 2026-11-08); capture replies verbatim.
- The drift guard **ignores date stamps** (a rebuild-only date change failed the guard, 2026-12-12).

### This repository

- New **`scripts/check_standard.py`** and CI (`.github/workflows/check.yml`): every version stamp matches
  `VERSION`, ESSENTIALS.md summarizes every principle, relative links resolve, and rule documents name no
  project or device (naming a project as a model or benchmark is allowed).
- README lists DISTRIBUTION.md and notes what is still to fold in: the Mac's user-level file and its
  `document-standard` skill. ADOPTION.md's register notes Kestrel as the origin of P1.
- ESSENTIALS.md and the printable guide updated; guide PDF rebuilt.

## 1.0.1 — 2026-12-12

### Rules made project-neutral (patch: wording only — no rule changed)

Jim asked that nothing specific to one project travel to others through the standard. Every rule's
reason and examples are now written in general terms; the rules themselves are unchanged. Removed from
inside the rules: IcomRigControl's scope-span command, QSO log, `NAudioPlayer`, Concentus/PdfPig and
Whisper.net package names; SDS Studio's SD card, SDS200 and hold/scan specifics (in PRINCIPLES.md,
STACK-DOTNET.md, QA.md, AUDIT-TRAIL.md's examples, and the printable guide's sample line).

For the record (provenance lives here, not in the rules): P1, P2, P11, P12, the version decisions, the
settings-window and platform-construction lessons, and the test-reliability rules were learned on
**IcomRigControl** (2026-08 to 2026-12); P5's "resume did not release a hold", the second
test-reliability case, and P3/P4's scope and backup examples on **SDS Studio** (2026-10 to 2026-11).
CLAUDE.md's "General rules only" rule now says exactly this. Printable guide rebuilt.

## 1.0.0 — 2026-12-12

### First version

Distilled from IcomRigControl's CLAUDE.md and audit catalog (August–December 2026) and SDS Studio's
CLAUDE.md (October–November 2026), with each rule rewritten to apply to any project:

- **ESSENTIALS.md** — the one-page summary that projects import into CLAUDE.md (Claude Code loads imported
  files in full every session, so the full documents are read on demand instead).
- **PRINCIPLES.md** — 16 engineering and design principles, each with its reason and the incident it came
  from: foundations first ("Rule #1"), never guess, only claim what you can test, backup of record, the
  honesty gate, fail safe, layers, gated side effects, secure by default, every bug gets a test, trust
  evidence, decision records, one source of truth, ask before redesign, lean dependencies, respect others'
  work.
- **QA.md** — the quality gates, the test-reliability rules (the `SerialIo` collection, inject-after-request),
  and IcomRigControl's 12-method audit catalog, made project-neutral.
- **AUDIT-TRAIL.md** — the five records every project keeps: changelog, findings ledger,
  Verified/Unverified lists, decision records, and git history.
- **WORKFLOW.md** — session start, phases and backlog, branches and PRs, CI, the docs pipeline and its
  source-of-truth manifest, hardware verification sessions, per-computer safety notes.
- **DOCUMENTATION.md** — the house documentation and installer standards (unchanged from the projects).
- **STACK-DOTNET.md** — the .NET/Avalonia rules and version decisions.
- **ADOPTION.md** — adoption tiers, the adoption PR, the register of all 17 KE4CON repositories, and
  **how the standard grows**: a project's new test procedure, audit method or rule is used locally,
  listed as a candidate in its findings ledger, then promoted here (next M/P number, minor version).
- **guides/How_To_Add_To_The_Standard.pdf** — a printable, step-by-step guide (with the exact words to say
  to Claude) for adding something new to the standard and syncing it into every project; built from the
  `.md` beside it by `scripts/build_guides.py`.
- **templates/** and **scripts/sync_standard.py** — the files a project needs to adopt.

To confirm: the wording of "Rule #1" (P1) is reconstructed from how IcomRigControl's notes use it; the
original lives in earlier session notes that were not available.
