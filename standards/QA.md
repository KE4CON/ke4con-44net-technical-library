# Quality Assurance (QA) Process

*KE4CON Engineering Standard v1.5.0 — how bugs are found, fixed and kept from coming back.*

> **In a nutshell.** Nothing merges unless it builds with zero warnings and every test passes on Windows,
> macOS and Linux. Every bug gets a regression test before you move on. Audits use named methods
> (M0–M12) chosen for the kinds of bugs the code can have, and every finding goes in the project's
> findings ledger. Before a release: static analysis, the multi-lens audit, the coverage-gap attack, and a
> full click-through on real hardware.

This is a **portable playbook**: each method finds a *different class* of bug. Ask for a pass by name —
*"Run the Multi-Lens Parallel Audit (M1) on this repo"*, *"Run M5 on the transport layer"*. Each project
fills in its **project hooks** (build/test commands, parsers, oracles, hot spots) once, at the top of its
findings ledger — see `templates/FINDINGS-LEDGER.md`.

> **Why a catalog, not one script:** a single audit — however thorough — reads the code one way and
> catches one slice of bugs. Each method below surfaces bugs the others structurally cannot. Two thorough
> static passes of the same code will still miss what a fuzzer, an oracle diff, or an hour of real use
> would catch in minutes.

---

## The one rule (non-negotiable)

> **Every bug found — by any method, by a user, or by the hardware — gets a regression test before you move on.**

A fix without a test can silently come back. A fix *with* a test stays dead. When a test you write to
reproduce a bug *passes* unexpectedly, the bug is elsewhere — keep the test (it documents intent) and keep
looking.

Corollary rules:
- **Verify before you fix.** A finding is a *hypothesis* until you have traced the real code path or
  produced a concrete failing input. Try to *refute* each finding first — audits produce false positives,
  and a wrong "fix" adds risk for no gain.
- **No silent caps.** If a pass bounds its own coverage (top-N, sampled, one module), say so. "I looked"
  must never read as "it is clean".
- **Keep a ledger.** Log every finding, fixed or deferred, in the project's findings ledger so status stays
  truthful across sessions.

---

## Quality gates

### Every pull request (enforced by CI)
| Gate | Rule |
|---|---|
| Build | Zero errors and **zero warnings**, on Windows, macOS and Linux. |
| Tests | The whole suite passes on all three. A failing test is never skipped, disabled or quarantined to get green. |
| Docs drift | Generated documents match their sources (`build_all.py --check`, ignoring date stamps; WORKFLOW.md). |
| Packaging | Where the project ships installers, a package smoke test installs and starts it. |
| Standard | The project's copy of this standard is current (a warning only, never a failure). |

### Before merge (the author's job)
- Run the fast checks locally on what you changed. For a CI fix, reproduce the failure first and show the
  same check passing.
- Read the commit message back against the real staged diff (`git diff --cached --stat`).
- Behavior changed? The user manual, the test checklist and the changelog change in the same PR.

### Before a release
Run **M0 → M1 → M8 → M10** (below), close or explicitly defer every open ledger item, and walk the
hardware test checklist on every supported platform the release claims. Confirm **Help → User Manual
(online)** opens the current manual and **What's new** shows this release's Change Log entry. Run the
screenshot capture command and look at every picture that changed; the shot list's LIVE/PHOTO "retake"
rows are done or explicitly deferred.

### Help menu test (every program with a window)
A unit test in each program checks, by reading the main window's layout file and the app-info constants,
that the Help menu or button exists with its three entries (User Manual (online), What's new, About), that
each entry is wired to its command, and that the manual and What's-new addresses are the published ones.
A second test runs the commands with a fake opener and checks the addresses passed. DOCUMENTATION.md
("Manuals on the web") sets the rule; the test is what keeps it from being forgotten.

---

## Keeping tests trustworthy

Flaky tests teach everyone to ignore red. These rules come from two real cases: CI false-failures where
socket tests timed out under full-suite load (2026-12-05), and a 500 ms fake-transport timeout that flaked
the same way (2026-10-18):

- **Timing and socket tests run alone.** Any test that binds a real socket, runs a background reader or
  relay loop, or asserts on something a timer or background task produces, goes in one non-parallel test
  collection (xUnit: `[CollectionDefinition("SerialIo", DisableParallelization = true)]`, and
  `[Collection("SerialIo")]` on each such class). Running in parallel with hundreds of unit tests starves
  them of CPU and they time out even at 30 seconds.
- **Generous timeouts or polling, never one tight fixed delay.** Use 5–10 seconds with a clear failure
  message, or poll until the condition holds.
- **Inject a fake reply only after the request was sent.** Poll for the written request (the frame or
  command your fake transport recorded), *then* inject the reply. Never inject after a bare fixed delay.
- **Platform-specific tests skip cleanly** on other platforms — and a platform port is not done until the
  real app has been run on that platform (see STACK-DOTNET.md, "every construction site").
- **Gated real-data tests.** Tests against a real device's data (a copy of a radio's card, a captured
  stream) run only when an environment variable points at the data, and never commit that data.

---

## Grounding data from documents (PDF tables and multi-column pages)

When values come from a PDF table or any multi-column or multi-section page — a register map, a command
reference, a pinout table, a parts list — **the extraction tool itself can silently drop or mis-pair
rows**, so "I read the real PDF" is not enough. Two known failure modes: (1) a two-column page run through
a flat text dump (`pdftotext` and similar) is read straight across both columns, so one row's key is paired
with another column's label; (2) a structured extractor that does not scope rows to the right section, or
derives a row's key from the row before it across a merged cell, lets entries from one section shadow
another's. Both look grounded and pass a "does this look right?" spot check. (Real, shipped bug,
2026-12-10: a menu catalog lost 18 entries and mislabeled 10 for one device.) Three controls, every time:

1. **Never use a flat text dump for anything tabular or multi-column.** Either render the page to an image
   (PyMuPDF `get_pixmap` at ~2.6× zoom) and read it, or use `pdfplumber` **cropped to one column at a time**
   with grid-aware `extract_table()`, which respects the ruled cell borders so columns cannot mix.
2. **Two different extraction tools, diffed mechanically; they must agree** (PRINCIPLES.md, P2). Proven pair
   for ruled tables: `pdfplumber` (rebuilds cells from the ruled lines) and PyMuPDF/`fitz` (groups words by
   position). A harness compares every row — tolerant of rendering noise, strict on which key maps to which
   label — and **fails on any disagreement**; the rendered page decides who was wrong.
3. **Assert structural invariants that fail loudly**, ideally in CI: keys contiguous with no gaps (a gap is a
   dropped row), the count matches the source's own stated count, section boundaries match the source's
   headers, no duplicate keys, every row has its required fields.

Discipline alone failed twice here; tools and invariants that fail loudly are the control.

---

## Testing against real hardware

These procedures apply to every hardware test session (WORKFLOW.md §6):

- **Test every "undo" command on the real device.** Never assume from the specification that one command
  reverses another (release, stop, unmute, restore, resume). Send it, then read the device's state back.
  (2026-11-29: the command assumed to release a hold did not; the hold command itself was the on/off
  switch, which no specification said.)
- **A device with more than one port: try every port, and make the app recognize the wrong one by its
  reply.** Helper, debug or sub-processor ports often enumerate just like the real one and give a
  misleading "no reply". Record each port's identity (USB IDs, first reply) in the Verified list, and turn
  the wrong port's reply into a clear message ("move the cable to the … port"). (2026-11-08.)
- Capture replies verbatim, and record the device, firmware, computer and operating system with every
  result (AUDIT-TRAIL.md, §3).

---

## Method catalog (ordered by bug-yield per unit of effort)

Each method: **Finds** · **Best for** · **How to run** · **Invoke by saying** · **Effort**.


### Tier 0 — Always-on (set up once, then they run forever)

#### M0 · Static analysis & the zero-warning gate
- **Finds:** null-derefs, undisposed resources, bad async, unreachable code, dead stores, type errors,
  culture-sensitive formatting bugs — whole *classes*, for free, on every build.
- **Best for:** any codebase; do this first, it's the cheapest ROI.
- **How to run:** turn analyzers/linters/type-checkers on at a meaningful level and make them part of the
  build. Curate the noise (silence purely stylistic rules in config) so the *real* warnings surface instead
  of drowning. Then triage every remaining warning — several are usually real bugs.
- **Invoke by saying:** *"Elevate static analysis and clear the warning backlog."*
- **Effort:** Low. One-time setup + a triage pass.

#### M0b · Dependency & secret scan
- **Finds:** known-vulnerable dependencies; secrets/keys accidentally committed.
- **How to run:** a vuln scanner (`dotnet list package --vulnerable`, `npm audit`, `pip-audit`) + a secret
  scan (e.g. `gitleaks`) over the history.
- **Invoke by saying:** *"Run a dependency and secret scan."*
- **Effort:** Low.

### Tier 1 — High-yield audits (run per release, or on demand)

#### M1 · Multi-Lens Parallel Expert Audit  ⭐ the flagship
- **Finds:** the broadest set — correctness, concurrency, resource, security, spec, reachability — because
  several *specialized* reviewers each read the whole codebase through **one lens** and go deep instead of
  broad-and-shallow.
- **Best for:** any substantial codebase; the highest-value single thing you can ask for.
- **How to run:** spin up **independent reviewers in parallel**, one per lens. A good default set:
  1. **Concurrency & resource lifecycle** — shared mutable state, locks across awaits, UI-thread marshaling,
     leaks (undisposed, unbounded growth, event-subscription leaks).
  2. **Correctness / feature logic** — off-by-one, unit/sign/rounding errors, boundary & rollover, state
     machines that can wedge, culture/timezone bugs. *Work a concrete example by hand to prove each.*
  3. **Security** — taint from every source (network/file/user/config) to every sink; auth; injection;
     SSRF; path traversal; secrets; deserialization.
  4. **Domain / spec conformance** — the code vs. the authoritative spec, field by field.
  5. **Resource & API surface** — public API misuse, error handling, disposal contracts, input validation.
  6. **UI / persistence / test quality** — data-binding correctness, reachability, round-trip/corruption
     tolerance, and *weak tests* (assert too little, no coverage of error paths, flaky-by-construction).
  - Give each reviewer: the scope, the rule to **cite `file:line` and give a concrete failure scenario**,
    and a **read-only, verify-don't-speculate** constraint. Then **adversarially verify** every finding
    (spawn skeptics that try to *refute* it) before you fix — kill the false positives.
- **Invoke by saying:** *"Run the Multi-Lens Parallel Audit — fan out the lenses, verify each finding, then
  fix the confirmed ones with regression tests."*
- **Effort:** Medium–High. The best return of any method here.

#### M2 · Oracle / Differential Audit
- **Finds:** subtle correctness bugs in any code with a *known-right answer* — parsers, encoders, format/
  protocol code, calculators, converters, anything with a reference implementation or a spec vector set.
- **Best for:** parsing/serialization/protocol/compatibility/math code. Turns *"I think it's correct"* into
  *"N discrepancies over M inputs."*
- **How to run:** run a **corpus** (real captured data if you have it, else spec examples + edge cases)
  through **both** your code and a **reference oracle** (a second implementation, a trusted library, or
  hand-computed spec answers), and **diff the output field-by-field**. Every mismatch is a candidate bug —
  then decide which side is right per the spec. Grow the corpus over time.
- **Invoke by saying:** *"Run an Oracle Diff of the parser/encoder against <reference> over a broad corpus."*
- **Effort:** Medium (need a corpus + a reference). Very high signal where it applies.

#### M3 · Deterministic Fuzzing (in CI)
- **Finds:** crashes and hangs on malformed/hostile/truncated input that no human would type.
- **Best for:** every input-parsing surface — parsers, codecs, importers, request/body handlers.
- **How to run:** a **seeded** (reproducible) fuzzer that throws hundreds of thousands of random + mutated +
  truncated inputs at *every* parse entry point and asserts **no throw, no hang** (bound it with a time
  budget). Put it **in the test suite** so it runs in CI — a fuzzer that only runs by hand rarely runs.
  Seed the mutation corpus with real, structurally-valid samples so it explores real branches.
- **Invoke by saying:** *"Add/run an in-CI deterministic fuzzer over every parsing surface."*
- **Effort:** Low–Medium. Cheap insurance against a whole crash class.

#### M4 · Property-Based & Round-Trip Testing
- **Finds:** invariant violations and asymmetries between paired operations (encode/decode,
  serialize/parse, compress/expand, save/load).
- **Best for:** anything with an inverse or an invariant ("parsing the thing I generated yields the thing").
- **How to run:** for every emitter, assert **generate → parse → equal**. For invariants, generate random
  valid inputs and assert the property holds (e.g. "sorted output is a permutation of input"). These catch
  bugs that example-based tests miss because they explore the input space, not one hand-picked case.
- **Invoke by saying:** *"Add round-trip / property tests for <X>."*
- **Effort:** Low–Medium.

#### M5 · Concurrency & Resource Audit
- **Finds:** data races, deadlocks, torn reads, UI-thread violations, and leaks — bugs that don't appear in
  normal use, then bite in the field.
- **Best for:** anything with threads, async, background loops, shared caches, or transports.
- **How to run:** three sub-passes —
  1. **Race hunt (review):** find shared mutable state touched from >1 thread with no synchronization;
     collection mutated while enumerated; check-then-act that isn't atomic; UI-bound collections mutated off
     the UI thread; locks held across `await`.
  2. **Stress test:** hammer the shared component from many threads for a bounded window; assert no
     exception (a crash-detection test).
  3. **Lock-ordering / deadlock sweep:** list every lock and the order locks are acquired; flag any two
     paths that take the same pair in opposite orders. **Do this whenever you've *added* locks.**
  - Plus a **leak review:** every `IDisposable`/`Closeable`/timer/CTS/subscription disposed; nothing grows
    without bound over a long session.
- **Invoke by saying:** *"Run the Concurrency & Resource Audit (race hunt + stress + lock-ordering + leaks)."*
- **Effort:** Medium. High-consequence bugs.

#### M6 · Security Taint Audit
- **Finds:** injection (SQL/command/XSS/CSV-formula), SSRF, path traversal, auth bypass / fail-open, secrets
  in logs or URLs, unsafe deserialization, missing security headers, regex-DoS.
- **Best for:** any app with a server, auth, file I/O, outbound HTTP, or subprocess launches.
- **How to run:** for each **source** of untrusted data (network, file, user input, config, packet), trace
  it to every **sink** (HTML/JS, SQL, shell, filesystem path, HTTP request, deserializer) and prove it's
  neutralized. Verify auth is **fail-closed** and comparisons are constant-time. Confirm no code path lets a
  read-only/exercise/replay mode perform a real side effect.
- **Invoke by saying:** *"Run a Security Taint Audit — source-to-sink on every untrusted input."*
- **Effort:** Medium.

#### M7 · Reachability & Dead-Code Audit
- **Finds:** features that are built and wired but **unreachable** (no menu/route/command opens them);
  dead code; commands bound to missing handlers; whole subsystems never called by the live path.
- **Best for:** apps with UI, menus, routes, command palettes, or plugin surfaces.
- **How to run:** from every entry point (menu item, route, CLI command, event subscription), trace to a
  live handler; list anything built but never reached. A compiler/linter won't catch an *orphaned feature* —
  it compiles fine, it's just invisible. Add a test that asserts every command/route resolves.
- **Invoke by saying:** *"Run a Reachability Audit — is every feature actually reachable, and is anything
  orphaned or dead?"*
- **Effort:** Low–Medium. (This class hides from every static tool.)

#### M8 · Coverage-Gap Attack
- **Finds:** untested error paths, reconnect/failover logic, and boundary handling — where bugs concentrate.
- **How to run:** run a coverage report; ignore the happy-path lines; go straight to the **uncovered**
  branches (error handling, retries, timeouts, edge cases) and write tests that exercise them. The
  uncovered lines *are* the risk map.
- **Invoke by saying:** *"Run a Coverage-Gap Attack — test the uncovered error/reconnect/boundary paths."*
- **Effort:** Low–Medium.

#### M9 · Docs / Spec Drift Audit
- **Finds:** behavior that contradicts the docs/manual/spec/comments — either a code bug or a doc lie; both
  matter.
- **How to run:** read the authoritative spec / user manual / API contract next to the code and flag every
  divergence (a shortcut the manual claims but the code doesn't bind; a menu item the code has but the docs
  omit; a comment that describes old behavior). Fix whichever is wrong.
- **Invoke by saying:** *"Run a Docs/Spec Drift Audit."*
- **Effort:** Low–Medium.

### Tier 2 — Real-world methods (need running, time, or hardware)

#### M10 · Human Click-Through / Feature Walkthrough
- **Finds:** the UI/rendering/interaction class that code-reading and unit tests structurally **cannot** —
  layout breakage, a control that does nothing, a dialog that throws on open, a wrong default.
- **How to run:** deliberately open **every** window/screen and exercise **every** feature once, against a
  written checklist — not random poking. This is the single highest-yield thing to do before a release.
- **Invoke by saying:** *"Walk me through a full click-through checklist,"* or drive it with an app-runner /
  browser-automation tool if available.
- **Effort:** Medium (manual), but irreplaceable.

#### M11 · Soak / Leak Test
- **Finds:** slow memory/handle/CPU growth and degradation that only appears after hours of runtime.
- **How to run:** run the app under realistic load for hours; watch memory, handle count, CPU. A flat line
  is a pass; a slope is a leak.
- **Invoke by saying:** *"Set up a soak test and watch for leaks."*
- **Effort:** Medium (mostly waiting).

#### M12 · Real-Endpoint / Fault-Injection
- **Finds:** integration bugs under partial reads, dropped connections, timeouts, and malformed/hostile
  responses from the other side.
- **How to run:** point the integration at a real (or faked) endpoint and inject faults — cut the
  connection mid-stream, return truncated/garbage payloads, stall responses — and confirm graceful
  degradation (no crash, no hang, correct reconnect).
- **Invoke by saying:** *"Run fault-injection against the <integration>."*
- **Effort:** Medium.

---

### Adding a method

The catalog grows. A project that invents a useful new kind of audit or test uses it locally first, then
promotes it here as the next number (M13, M14, …) — see ADOPTION.md, "How the standard grows". Existing
method numbers never change, so old ledger entries stay meaningful.

---

## How to pick methods for a given codebase

| If the code has… | Run, in order |
|---|---|
| **A parser / encoder / protocol / format** | M2 (oracle), M3 (fuzz), M4 (round-trip), then M1 |
| **Threads / async / transports / schedulers** | M5 (concurrency), M1, then M11 (soak) |
| **A UI (desktop/web/TUI)** | M7 (reachability), M1, M10 (click-through) |
| **A server / auth / file I/O / outbound HTTP** | M6 (security), M12 (fault-injection), M1 |
| **Business/domain logic with a spec** | M9 (spec drift), M2 if a reference exists, M1 |
| **Anything, before a release** | M0 → M1 → M8 → M10 |

You don't run all twelve every time. **Pick the two or three whose bug-class your code actually has**, plus
M1 as the general net. Rotate methods across sessions — a method you ran last time has diminishing returns
this time; a method you *haven't* run is where the next bugs are.

---

## Per-session workflow

1. **Baseline green.** Run the test suite; confirm it passes *before* changing anything.
2. **Pick the method(s)** for this session (see the table). State which at the top — don't scatter.
3. **Hunt.** For each finding: verify it (trace the path or reproduce it) → **write a failing test (red)** →
   fix the smallest thing (green) → confirm the whole suite is still green → commit with a message that
   names the bug and root cause.
4. **Adversarially verify** anything you're not certain of before you fix it. Kill false positives.
5. **Log** every finding — fixed or deferred — in the project's findings ledger (AUDIT-TRAIL.md).
6. **Update** whatever plan/spec/doc the fixes touched so status stays truthful.

---

## Recording results

Every audit session adds an entry to the project's **findings ledger** (AUDIT-TRAIL.md): the date, the
methods run, the scope (and any cap on it), and one line per finding with its status —
☑ fixed · ◐ partial · ☐ open · ⏸ won't-fix (with reason). Findings fixed in code also get a changelog entry.

## Emergency operations check (P17)

For operator-facing changes, run the P17 acceptance check in PRINCIPLES.md. Record results by platform, including any help needed. Keep untested paths visible at handoff.
