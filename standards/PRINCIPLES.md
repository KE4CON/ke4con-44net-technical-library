# Engineering and Design Principles

*KE4CON Engineering Standard v1.5.0 — the standing rules every decision follows.*

> **In a nutshell.** Order the work so nothing finished has to be redone. Never guess — and verify
> independently. Only claim what you can test.
> Protect the user's data. Be honest about what is not yet confirmed. Fail safe. Keep the layers apart.
> Write every decision down with its reason.

Each principle says **what** it is, **why** it exists (usually a real incident), and **how** to apply it.
Projects may add principles of their own; they may not weaken these.

---

## P1 · Order of work — never redo completed work ("Rule #1")

**What.** In Jim's words: *"I do not want to have to redo work we have already completed."* Before any
multi-part work starts, set the **order of work** deliberately, so that finished work never has to be torn
up later. When a new requirement or decision lands mid-project, **re-check the remaining order before
resuming** — never simply carry on from where the old plan pointed.

**Why.** A multi-board hardware project began detailed schematic and board-layout work on the two boards
that every other board connects *through*, while the boards feeding requirements into them were still
undesigned. A separate upstream decision then invalidated much of that work; both schematics and both
layouts were discarded and restarted from scratch. Weeks of real work were lost — not to a technical
mistake, but to a **sequencing** mistake. (Standing rule since 2026-08-31.)

**How.**
- **Most-constraining first.** Whatever decision narrows the most other decisions is made first. Anything
  that can invalidate a whole branch of work is a gate, and gates come before the work they gate.
- **Freeze interfaces before building the things that meet at them.** A written interface contract (a
  signal list, pinout, power budget, protocol, API) is cheap to change; a schematic, layout or
  implementation built against a guess is expensive. Contract first, implementation second — for hardware
  exactly as much as for software.
- **Spokes first, hubs last.** A component that many others connect *through* inherits its requirements
  from all of them; designing it first guarantees rework. Define each spoke's interface, then build the hub
  against frozen contracts.
- **Cheap before expensive; irreversible last.** Documents and prototypes before builds; purchases, fabrication
  orders, cut metal and anything published externally go at the end of their chain, never mid-chain.
- **Validate the premise before scaling on it.** If the project has a go/no-go gate ("this must measure
  under X or the architecture changes"), run it *before* building everything that assumes it passed.
- **When new scope lands, re-sequence before resuming.** Ask directly: does this change anything not yet
  built? If so, fold it in now, while it is still only a document change.
- **In software: foundations first, one piece per pull request (PR).** The engine or API lands first (no
  visible change), then the screens that use it, then the polish — each its own PR, in a numbered sequence
  planned before coding. A structural change (a new menu bar, a new layer, a shared API) lands before the
  features that depend on it. Never mix a refactor and a behavior change in one PR.
- Build phases in the order the project's CLAUDE.md lists them; do not jump ahead without an explicit go.

## P2 · Never guess — ground every value in the primary source, then verify it independently

**What.** Calculate it, measure it, or pull it from a definitive source — then verify the result a second,
independent way. This covers every number or fact that feeds code, hardware or a document: protocol bytes,
file columns, units, scales, defaults, coordinates, dimensions, pinouts, component values, clock
frequencies, API signatures, file paths. Where the specification is silent, ambiguous or garbled, say so —
in a code comment **and** in the project's "Unverified" list. The bar is "checked against a source", not
"seemed right" or "matched what I expected".

**Why.** Guesses look exactly like facts. A protocol command was once written from memory instead of from
the manual — it would never have worked on the real device — and even its first fix got a field's length
wrong (3 bytes instead of 6), caught only by rendering the manual's diagram at high zoom and counting the
bytes. A schematic generator computed wire-to-pin positions from an assumed layout formula instead of the
real symbol library; the wires landed *near* the pins but not on them, the connections silently did not
exist, and the tool's own electrical check had a blind spot for exactly that failure. An extraction script
read a device's menu table from a PDF and silently dropped or mislabeled 28 entries, so the app would have
sent a correct command to the *wrong* setting.

**How.**
- Read the real document. For a diagram or table, render the page and read it — never work from memory,
  a remembered convention, or "how it usually works". Count the bytes.
- **Two independent tools must agree.** For any mechanical extraction or verification of ground-truth
  data, run two completely different tools (a different library *and* a different method, so their blind
  spots differ) and diff their outputs. Where they disagree, a third source — a direct read of the
  rendered page — breaks the tie. One tool's self-consistent output is not verification. (Standing rule
  since 2026-12-10.)
- **Tables in PDFs need the three controls in QA.md** ("Grounding data from documents") — never a flat
  text dump.
- A single automated check passing is not proof if it has a plausible blind spot for the error just made;
  add a direct read-back of the real data.
- Cite the source (document, version, page or sheet) next to the constant. Name every magic number and
  command string as a constant.
- When two sources disagree, record both and which one you followed.
- A community library or forum post is evidence, not proof: label it "community" until confirmed.
- Before citing a file path, command or API in code or a document, confirm it exists (list it, open it)
  — never infer it from a similar path or from how it "should" be laid out.

## P3 · Only claim what you can test

**What.** Support only the hardware, platforms and integrations you can actually test. Code may *tolerate*
more, but no document, screen or release note may *claim* it.

**Why.** An untested claim becomes a support promise you cannot keep. Supporting only the devices you
own — even when a file format or protocol also covers a sibling model — keeps every claim honest.

**How.** Write the scope decision into CLAUDE.md, mark it LOCKED with the date, and list what is
deliberately excluded and why.

## P4 · Protect the user's data — backup of record

**What.** The user's own data (a logbook, a radio's programming card, an incident record) is sacred. The
program keeps its own local record first; everything else is a best-effort extra.

**Why.** EMCOMM discipline: when the network, the cloud service or the other program fails, the operator
still has a complete record — the local log is written first, a device's storage is backed up before every
write, and no upload, alert or bridge can stop either.

**How.**
- Back up before every write to user data. Keep the backup outside the folder the device reads.
- File formats you edit round-trip **losslessly**: an unedited file comes back byte-for-byte; unknown
  records and fields are kept as-is, in place.
- No integration (sync, upload, push alert, bridge) may be a dependency that stops the local record.
- Validation errors block saving; warnings never do.

## P5 · Be honest about what is verified — the honesty gate

**What.** Every project keeps two lists in its CLAUDE.md: **Verified** (confirmed on real hardware or real
data, with date, version and machine) and **Unverified** (built from the specification but not yet
confirmed). Anything on the Unverified list is never presented as fact — not in code comments, not in the
manual, not in the user interface.

**Why.** A feature that *sends* the right bytes is not the same as one that *works*. The gap between them
is where field failures live. (A "resume" command was assumed, from the specification, to release a hold;
on the real device it did not.)

**How.**
- A control or feature that is not hardware-confirmed says so where the user sees it.
- When something is confirmed, move its line from Unverified to Verified, with the evidence.
- When something is disproved, fix it, add a regression test, and record what the hardware actually did.
- The hardware test checklist marks every Unverified item (★) so a test session closes them.

## P6 · Fail safe — never crash the main loop

**What.** Background work, network calls and integrations catch their own errors, record them, and show
them in the status line. They never throw back into the polling loop, the event dispatcher or the user
interface thread.

**Why.** One flaky web service must not stop the radio from being controlled or the log from being
written.

**How.**
- Network-calling services never throw to their caller's loop; they return a result or record an error.
- Never swallow an exception silently — log it and surface it.
- Use cancellation tokens on every asynchronous path; never block with sleeps.

## P7 · Keep the layers apart

**What.** Each project defines its layers (for example: protocol → model → services → user interface) and
code never reaches across them. The user interface never speaks the wire protocol or parses files itself.

**Why.** Layers are what make the code testable with fakes, portable to a headless server, and
understandable a year later.

**How.** Write the layer list into CLAUDE.md. All device I/O goes through an interface that tests can fake.
Do not refactor another layer unless the current phase requires it.

## P8 · Real-world side effects need a deliberate, gated path

**What.** Anything that acts on the world — keying a transmitter, writing to a radio, sending a message,
deleting a file — goes through one explicit, guarded path. Test, exercise and replay modes can never
perform the real action.

**Why.** Software that can key a transmitter is safety-critical. Nothing should transmit unintentionally,
or as an unidentified station.

**How.** Identify every side-effect path in the project's audit hooks. Confirm actions that cannot be
undone. Audit these paths first (QA.md, M6).

## P9 · Secure by default

**What.** Secrets never go in source control. Network services listen only on a trusted LAN or VPN,
require a non-empty token, and fail closed.

**How.** User settings and secrets live in the operating system's per-user app-data folder, never beside
the program and never in the repository. Never run a remote-control server with an empty token. Never
forward its port to the internet.

## P10 · Every bug gets a regression test

**What.** Before moving on from any bug — found by an audit, a user or the hardware — write a test that
fails without the fix and passes with it.

**Why.** A fix without a test can silently come back. This one habit is what makes the bug count go down
and stay down. (See QA.md, "The one rule".)

## P11 · Trust evidence, not memory

**What.** Never assume an earlier session left things intact. Build and test before changing anything.
After any large write, check the file's size and line count against expectation and read both its start
and its end.

**Why.** A user manual was once found on GitHub silently truncated to 86 lines, missing its whole first
half, for an unknown time — every check had searched for a keyword deep in the file, never its length or
its first line.

**How.**
- Build and run the tests at the start of every session.
- After a large write: line count or size against an independent estimate, and read the first and last lines.
- **Before relying on a status claim** ("is this feature done?", "is this safe to build on?"), check it
  against the code or `git log`. Documents drift; code and commits are the ground truth.
- **A commit message is a claim too**: read it back against `git diff --cached --stat` before every commit.
  (The same wrong, copy-pasted message was once committed twice in a row — the second time right after the
  first was caught.)

## P12 · Write every decision down, with its reason and its trigger to revisit

**What.** A decision that took research (which framework version, which library, which design) is recorded
in CLAUDE.md as **DECIDED (date)**, with the findings, the choice, and the specific new evidence that would
reopen it.

**Why.** Without the reason, the same question is researched again every few months, and sometimes
answered differently. (Examples: the framework-version decisions in STACK-DOTNET.md.)

**How.** Use the decision-record format in AUDIT-TRAIL.md. "Do not revisit without new evidence" means
exactly that.

**Before recommending anything**, review the entire available conversation chain, including earlier
recommendations, related discussions, owner corrections and commitments. Check current project files
and the shared decision record.
Distinguish a proposal from an approved choice. For purchases, check what was deferred, ordered or
received. Do not schedule work as immediately possible if a prerequisite is missing.

If relevant history is missing, say what you could not verify. Ask a focused question if the gap
could change the recommendation. Correct factual errors explicitly. If the owner changes direction
or new evidence warrants a review, name the previous choice and explain what changed. Compare both
options against the same criteria and describe the impact on cost, timing and completed work.
Keep the existing choice until the owner approves a replacement. Record the decision and its reason
where both Claude and Codex can read it.

On December 14, 2026, advice assumed deferred equipment was available and then switched a selected
component without explanation. Checking the record first prevents unnecessary purchases and rework.

## P13 · One source of truth for every generated file

**What.** Every generated deliverable — published documents built from doc sources, bundled or minified
assets, code generated from schemas, API docs from comments, a README that restates a status — has
**exactly one declared source** and is **never edited by hand**. Edit the source, then regenerate.

**Why.** A project's published manual was built only from per-chapter files, while new chapters were
written for months into a different file that nothing built from. The published manual silently fell
months behind and nobody noticed, because regenerating depended on remembering. A written reminder is not
enough; the only reliable fix is a mechanical check. (Standing rule since 2026-12-06.)

**How.**
- **Declare it:** each project's CLAUDE.md has a source-of-truth manifest — every generated deliverable,
  its one source, its one rebuild command, marked "never hand-edit" (WORKFLOW.md §5).
- **Bind regeneration to the edit:** a change to a source regenerates its outputs in the same commit, with
  one project-level rebuild command (`templates/build_all.py`).
- **Enforce it in CI:** rebuild from source on every push and pull request and fail if the committed output
  differs. Compare the **deterministic text intermediate** (the generated Markdown), not byte-unstable
  .docx/.pdf, and **ignore volatile lines such as a "Generated <date>" stamp** — a plain `git diff` would
  fail every day. Optionally mark the check Required in branch protection so the Merge button stays grey
  until it passes.
- **Set it up when the artifact is created,** not "later".
- **Link, do not restate.** A fact that lives in one place (a status, a version, a number) is referenced
  everywhere else, never copied — every duplicate is one more place to go stale.

## P14 · Ask before redesigning; build in phase order

**What.** Do not start a user-interface redesign, a new phase, or a backlog item without the owner's
explicit go. Clarify direction with a mockup first.

**Why.** The owner decides what the product is. A "Possible future features" list is a parking lot, not a
plan.

## P15 · Lean, portable dependencies

**What.** List a package in CLAUDE.md (with version and reason) *before* adding it. Prefer fully managed,
cross-platform libraries that run on Windows, macOS, Linux and the Raspberry Pi. Pin around known
vulnerabilities, and do not remove a pin until the fix is confirmed upstream.

**Why.** Every dependency is code you did not write and must keep secure. A native-only library quietly
drops a platform.

## P16 · Respect other people's work

**What.** Do not reproduce copyrighted product photography or redistribute a manufacturer's data files.
Credit and license-check any borrowed code or test data (for GPL projects: compatible licenses only).
Read the data from the user's own device instead of bundling it.

## P17 · Design for emergency operations under stress

**Why.** On December 19, 2026, the owner described real activations where time pressure leaves
little room to remember technical settings. A trained volunteer may be returning after months away.

**What.** Make familiar tasks repeatable by muscle memory. Guide unfamiliar tasks one step at a time.
On Windows, macOS and Linux, operators must be able to set up, use and recover the system without
commands, scripts, programming, editing files or knowing operating system internals.

**How.**
- Keep names, control positions, shortcuts and action order consistent across platforms, projects,
  training and live operations. Clearly label training mode and prevent unintended live actions.
- Offer safe defaults, device detection and reusable site profiles. Show what was selected.
  Allow correction, Back and Cancel without losing work. Keep advanced controls out of routine paths.
- Explain failures in plain language. Show what still works and one clear next step. Preserve work
  across interruptions. Keep essential local tasks usable offline. Identify unavailable services.
- Retain P8 and P9 safeguards. Never silently transmit, overwrite records or bypass authentication.
- Claude and Codex use this same rule. Before handoff, record the operator steps, test evidence
  and remaining gaps in the shared project record so the next assistant can continue.

**Acceptance check.** Have a representative operator start a task, repeat it from a saved profile
and recover from a missing device or network without a manual or terminal. Check each supported
platform. Record time, errors, prompts and help needed. Treat untested scenarios as unverified.
