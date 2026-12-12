# Audit Trail

*KE4CON Engineering Standard v1.2.2 — the written record every project keeps.*

> **In a nutshell.** Five records, kept current in the same pull request as the work: a **changelog**
> (what changed, when, which PR), a **findings ledger** (what audits and testing found, and what happened
> to each finding), **Verified / Unverified lists** (what is confirmed on real hardware and what is not),
> **decision records** (what was decided, why, and what would reopen it), and **git history** with honest
> commit messages and PR descriptions. Anyone — including a future you, or an AI assistant starting cold —
> can answer "what happened and why?" without asking.

---

## 1 · The changelog — `docs/CHANGELOG.md`

A running diary of changes, **newest first**, in plain language a user can follow.

```markdown
## 2026-11-29

### Release button fixed — it never actually released (PR #2)

On the real device, the command assumed to undo a hold did nothing. Release now
sends the command the device actually uses, and Resume releases every hold first.
Confirmed on the device the same night.
```

Rules:
- One `##` heading per date, one `###` per change, ending with the PR number.
- Say **what changed for the user and why** — not a list of files.
- Written in the same PR as the change. The changelog is itself a source document: it is published with
  the other guides (`build_all.py`) but never generated from anything else.
- A project adopting the standard starts its changelog with a short summary of its history so far.

## 2 · The findings ledger — `docs/internal/audit/FINDINGS.md`

The record of every audit and test session. It starts with the project's **audit hooks** (build and test
commands, parsers, reference oracles, concurrency hot spots, side-effect paths) so any method in QA.md can
be run without rediscovering them. Then one entry per session, newest first:

```markdown
### 2026-11-29 — M12 Real-endpoint (the real device, firmware 1.27.00, on USB)
Scope: five remote commands only.
- ☑ The "resume" command did not release holds — fixed: release re-sends the hold command (PR #2). Test: DeviceTests.Resume_releases_every_hold…
- ☐ How a long press differs from a press — open; the key tried looks the same for both.
```

Status marks: ☑ fixed · ◐ partial · ☐ open · ⏸ won't-fix (with the reason). Every ☑ names its regression
test. Every deferred item says why. Template: `templates/FINDINGS-LEDGER.md`.

## 3 · Verified and Unverified lists — in `CLAUDE.md`

The honesty gate (PRINCIPLES.md, P5) made concrete.

- **Verified on real hardware / real data** — one section per test session, headed with the **date, the
  device and its firmware, the computer and operating system**. Each line says what was sent, what came
  back, and what that proves. Quote real replies.
- **Unverified on hardware** — everything built from a specification but not yet confirmed, grouped by
  feature. Each line says where the value came from (spec page, community source, inference).
- Moving a line from Unverified to Verified happens in the same PR that records the evidence.
- The hardware test checklist marks each Unverified item with ★ and quotes its CLAUDE.md line; its build
  fails if that line no longer exists, so the two lists can never silently drift apart.

## 4 · Decision records — in `CLAUDE.md`

For any choice that took research. Format:

```markdown
## .NET Version Decision (DECIDED 2026-12-02 — do not revisit without new evidence)
FINDINGS: .NET 11 is short-term support and ends the same month as .NET 10 LTS.
DECISION: stay on .NET 10 LTS; move straight to .NET 12 LTS.
REVISIT WHEN: a dependency requires .NET 11, or .NET 12 LTS ships.
BEFORE CHANGING: confirm Avalonia supports it; retarget on a branch; full suite; update CI and installers.
```

Also recorded the same way: **scope decisions** (LOCKED, with date), **package choices** (the NuGet list,
with the reason for each), and **features deliberately excluded**.

## 5 · Git history, commits and pull requests

- **One logical change per commit and per PR** (PRINCIPLES.md, P1).
- **Commit message**: a short summary line naming the area ("Phase 4: …", "Docs: …", "CLI: …"), a blank
  line, then *what* changed and *why* — the root cause for a bug fix. **Read it back against
  `git diff --cached --stat` before committing — every time.**
- **PR description**: Summary · What changed · Testing (commands run, counts, hardware checks) · Not
  covered. State plainly what was *not* tested.
- **Merge with a merge commit**, not squash, so each step of a multi-PR feature stays in the history.
  Delete the branch after merging.
- **AI-assisted work is labeled.** Commits and PRs made with Claude carry its attribution lines, and the
  PR links the session that produced it.
- **Never rewrite published history** (no force-push to `main` or to someone else's branch).

## 6 · Phase status and project status currency — in `CLAUDE.md`

Each phase line carries its state and date: `IN PROGRESS 2026-10-18` → `COMPLETE 2026-11-08 (1,257 tests)`,
with what closed it out and what is still to do. A phase is not COMPLETE until its user documentation and
changelog are updated in the same commit.

CLAUDE.md's phase/status lines are the **single authoritative statement** of where the project is
(PRINCIPLES.md, P13 "link, do not restate"):
- A README badge or status section **links to** CLAUDE.md; it never restates the status.
- **Update the status in the same commit that completes the milestone** — never "in a later docs pass";
  a deferred status update tends never to happen.
- A request to edit one section of CLAUDE.md or the README is a **scoped edit**; it does not imply checking
  the rest of the file. For a full consistency check, ask for one explicitly: *"read CLAUDE.md and the
  README top to bottom and flag anything that contradicts the code or git log"* — worth doing after every
  milestone.
- Before relying on a status claim for a real decision, verify it against the code or `git log`
  (PRINCIPLES.md, P11).
