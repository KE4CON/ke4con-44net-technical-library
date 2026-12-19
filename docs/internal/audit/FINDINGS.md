# ke4con-44net-technical-library — Findings Ledger

Every audit and test session, newest first, and what happened to each finding.
(KE4CON Engineering Standard — `standards/QA.md` and `standards/AUDIT-TRAIL.md`, §2.)

Status: ☑ fixed (name the regression test) · ◐ partial · ☐ open · ⏸ won't-fix (give the reason).

## Adoption audit — KE4CON Engineering Standard v1.5.0 (2026-12-19)

Reviewed d66ea9f250 against Engineering-Standards 6dca62e482 (Light). Confirmed the Claude import, version workflow, Git attributes, ignore file and change log. The applicable standard documents matched upstream. This review covers repository setup. Product behavior remains unverified.

- ☐ Principles and audit trail. Record an independent source, relevant decision and observed result for the scenario below.
- ☐ Documentation. Verify the guide rebuild and drift check or document the equivalent process. No docs/build_all.py was found. Check recovery steps against the current guide.
- ☐ P17. Use the saved 44Net reference offline to find the isolation check and rollback steps. Verify each reference against its source. Record first use, repeat use and recovery by supported platform, including elapsed time, errors, prompts and help needed.

## Audit hooks — fill in once, keep current

| Hook | This project |
|---|---|
| **Languages / stack** | |
| **Build command** | |
| **Test command** | |
| **Coverage command** | |
| **Static analysis / lint** | |
| **Run / launch the app** | |
| **Input-parsing surfaces** (fuzz targets, M3) | |
| **Reference oracle** (M2) | |
| **Concurrency hot spots** (M5) | |
| **Security-sensitive surfaces** (M6) | |
| **Real-world side effects** (P8) | |
| **Canonical spec / docs to check against** (M9) | |
| **Known-latent list** | see CLAUDE.md "Unverified on hardware" |

---

## Candidates for the standard

Lessons from this project that may belong in the KE4CON Engineering Standard for every project
(ADOPTION.md, "How the standard grows"). One line each: the rule or method, the evidence, and why it is
general. Mark ☑ with the standard's version once promoted.

- ☐ <rule or method> — evidence: <session / incident> — general because: <reason>.

---

## Sessions

### 2026-12-14 — Engineering Standard 1.4.1 (PR #9)

Compared the 1.2.2 copy at `7bdb1fa` with the shared standard. Checked the 11 generated files against `sync_standard.py` output from Engineering-Standards commit `5cca288` with `--no-dotnet`. This check covers the standards files only. Application behavior was outside its scope.

### YYYY-MM-DD — <Method(s), e.g. M1 Multi-Lens + M3 Fuzz> (<who / where / which hardware>)
Scope: <what was covered — and any cap on it>.
- ☑ <finding> — fixed in PR #N. Test: <TestClass.TestName>.
- ☐ <finding> — open: <why deferred>.

---

## Sessions

### 2026-12-12 — Registered under the standard 1.2.2 (Pass 1; tier: Light, provisional)
Registration only: `standards/`, the CLAUDE.md import, this ledger, the changelog and the version check. Not covered: everything else.
- ☐ Adoption audit (Pass 2): compare the project with each document in `standards/`, fill in the audit hooks above, record each gap here.

## 2026-12-19 | P17 review pending

Check that a reader can find the relevant local recovery instructions without internet access. Label any steps requiring an administrator. Record assistance needed and results before claiming verification.
