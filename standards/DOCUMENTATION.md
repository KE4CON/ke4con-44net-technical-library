# Documentation and Installer Standards

*KE4CON Engineering Standard v1.4.1 — applies to **every** user-facing document (installation guide, user
manual, programming guide, README) and **every** installer or setup script, in every project.*

> **In a nutshell.** Write for a busy, non-technical reader who copies commands literally. Spell out every
> click and say what they will see. Lead with a short summary. Automate installs with a one-command setup
> script. Every project ships an Installation Guide, a User Manual and a Programming Guide, generated from
> per-chapter JSON in the navy-and-gold house style, as both .docx and printable .pdf.

### Audience & voice
- Assume a **lazy, non-technical reader**: does the least effort, won't read ahead, copy-pastes literally.
- **Plain, simple, layman's language**; short sentences. Detailed but easy to follow.
- **Spell out every step and click**; name the exact button/menu/field label. Say **what the reader will see** after each action.
- **Front-load a short "In a nutshell" / "Quick version" summary** at the top of each document and each chapter, so a skimmer still succeeds.
- **Define every acronym in full on first use** — e.g. "Application Programming Interface (API)" — then use the short form. **In a multi-chapter document, define it again on first use in every chapter**, because readers jump straight to a chapter.
- **Highlight every acronym's first definition** (standing rule, 2026-09-15): highlight the whole definition — expansion and short form together — where it is first spelled out (per chapter, or per document without chapters). Later uses stay plain. It reinforces the term and makes the definition easy to find when the reader flips back. In Markdown→PDF pipelines wrap it as `<mark class="acro">…</mark>` (soft yellow, `#FFE680`); in python-docx set the run's highlight to yellow (`WD_COLOR_INDEX.YELLOW`). Part numbers, product names, call signs, units and code identifiers are not acronyms for this rule. **Check it mechanically** before publishing — and test the checker against a known case.
- **Highlight every math symbol's first definition too** (2026-09-15, "the symbols always confuse me"): the first time a chapter uses a symbol (*f*<sub>s</sub>, *P*, ≈, ⇒, log<sub>10</sub>, π, a Greek letter), highlight the phrase that says what it means — e.g. "*f*<sub>s</sub>, the sample rate" — with `<mark class="sym">…</mark>`. Never give one symbol two meanings in the same chapter (rename one and say which letter textbooks use). Every symbol must be readable aloud in words at its first use. Keep an explicit per-chapter symbol list and check it mechanically.
- **Explain internal reference codes before using them** (2026-09-15): project shorthand such as feature IDs (T19), decision numbers, plan steps (B3) or equipment items is as opaque as an undefined acronym. (1) Before the first code in a chapter, give a **key** explaining each code *system* — which list it comes from, what the letters and numbers mean — highlighted with `<mark class="ref">`. (2) Every specific code's first mention in a chapter carries its name in words: "transmit predistortion (feature T19)", never a bare "(T19)". (3) Where two code systems share a letter, say which list every time. Check mechanically that the key comes before the first code.
- **Never use a placeholder a reader might type literally** (e.g. `SERVER-IP`). Tell them to substitute their real value and give a concrete example.
- **Anticipate common errors** and say exactly what to do about each.
- **Length is not a concern — thoroughness is.** Never trade completeness for brevity.
- **American English spelling** (color, center, meters).

### User manuals — depth standard (the APRS-Command User Manual is the benchmark)
- Roughly **1,500–1,800 words and ~33 content blocks per chapter**.
- **Name every UI element exactly**; **tabulate every field / column / option** with a plain-language "what it means".
- Use sub-sections for variations/edge cases; **end every feature chapter with a Troubleshooting section** (symptom → fix).
- Include dedicated **reference chapters**: Troubleshooting & FAQ, Glossary, Keyboard Shortcuts, Menu/Navigation Reference (and Licenses & Credits where relevant).
- **Ground every step in the real application UI / source** — read the actual screens; never guess a label.

### Installation guides — standard (the OpenTrack Installation Guide is the model)
- Lead with a short **"In a nutshell"** summary of the whole install (download → run → answer prompts → done).
- **Spell out every click**, name exact buttons/menus, and say **what the reader will see** after each step.
- **Automate first:** the primary path is a **one-command setup script** with **interactive prompts** (Enter accepts each default); keep by-hand steps only as a clearly-marked fallback.
- Never use a literal placeholder (e.g. `SERVER-IP`) in a step — tell the reader to use their real value with a concrete example (`http://192.168.1.50:5035`).
- Remove tricks that cause failures (e.g. "drag the folder into the window" instead of typing a path); use the real folder/file names.
- Cover **every operating system** the product supports (e.g. Windows and macOS), each spelled out.
- End with a **Troubleshooting** section (symptom → fix) and a backups / keeping-it-running note where relevant.

### Programming guides — standard (the APRS-Command / OpenTrack Programming Guide is the model)
- A developer / maintainer book that explains **how AND why** the code works — plain enough for a curious non-programmer to follow, deep enough for a maintainer.
- Every section answers **What it does → Why it was built this way → How it works**.
- **Define jargon inline** with a "Jargon, in plain words" callout; open each chapter with a "What This Is / What It Is For" and a one-sentence-version callout; close with "Why It Matters / Design Takeaways" and a **maintainer's rule** callout.
- **Ground every claim in the real source** — read the actual files and quote exact code excerpts; never invent class names, methods, or paths.
- Built on the same per-chapter-JSON pipeline (Markdown is the living source of truth). No screenshots — it is a code book.

### Installers / setup
- **Automate as much as possible**: a **one-command setup script** with **interactive prompts** whose defaults are accepted by pressing **Enter**. The fewer chances to fail installing, the better.

### House visual style — "Look B" (DECIDED 2026-12-12 — do not revisit without new evidence)

**Findings.** Two navy-and-gold looks existed. The *current* APRS-Command manuals (User Manual,
Programming Guide, Quick Start Guide, Fact Sheet in its `docs/published/`) are built by its
`docs/manual-build/style.py` pipeline; an *older* hand-made look (Calibri, navy `#0F2A4A`, a white cover
with a navy title bar, Note/Tip/Caution/Important callouts) survives only in its `docs/archive/` and one
primer. A copy of the older look had been recorded elsewhere as "the house style", while the projects'
generators used the current one. Measured 2026-12-12 by reading the Word files' XML and, independently,
with python-docx (both agree), and by comparing the style code (the values were identical).
**Choice (the owner, 2026-12-12):** the current look, "Look B", is the house style for every document.
**Reopen only if** the owner changes the look of the model documents.

| Element | Look B value (from the model `style.py`) |
|---|---|
| Body font | Segoe UI 10.5 pt, ink `#222B38`, line spacing 1.15 |
| Headings | Segoe UI Semibold — level 1: 19 pt navy `#1F3A5F`; level 2: 13.5 pt blue `#2E6DA4` |
| Code | Consolas 9.5 pt |
| Navy / deep navy / gold | `#1F3A5F` / `#17314F` / `#D9A521` (gold = rules and the cover kicker) |
| Muted text | `#64748B`; on navy: `#C7D6E8` and `#9FB3CC` |
| Cover | full navy page: gold kicker line, big white title, gold subtitle, gold rule, document kind, tagline, author, date |
| Chapter opening | the chapter number in a navy box, title beside it on a pale panel `#EAF0F6`, gold rules, "In this chapter" list |
| Running header / footer | centered title over a gold rule / navy rule, then attribution left and "Page X of Y" right |
| Callouts (fill · border · label) | Note `#E7F0FA`·`#2E6DA4`·navy; Tip `#E8F5E9`·`#43A047`·`#2E7D32`; Important `#FFF4CC`·`#E0A800`·`#8A6D00`; Warning `#FDECEA`·`#D9534F`·`#A32A2A` |
| Screenshot placeholder | fill `#F1F5F9`, border `#94A3B8` |

- **Copy the model `style.py`; never retype it** — and never reconstruct the look from the words "navy and
  gold". The model is APRS-Command's `docs/manual-build/style.py`; a project keeps one copy in
  `docs/docs_generators/style.py`. Where this table and that file disagree, the file wins and this table
  is corrected.
- **Segoe UI is a Windows font.** Final .docx and PDF files are built on Windows (Word, as below). A PDF
  made on macOS or Linux substitutes another font — fine for checking content, not for publishing.
- **The older look ("Look A") is retired.** Any tool, template or Claude skill that still produces it is
  updated to Look B or taken out of use.
### House doc pipeline
- The Look B python-docx house style (`style.py`, above). **Markdown is the living source of truth**; the styled `.docx` / PDF is generated from **per-chapter JSON** (`chapters/*.json` + a `build.py`) — the same pipeline as the APRS-Command manual and the OpenTrack guides.
- Each project ships three core documents: **Installation Guide, User Manual, Programming Guide.**
- **Every guide is published as both .docx and a printable .pdf** in `docs/published/` (Jim prints
  them — 2026-10-18). Each `build.py` writes the PDF automatically through
  `docs/docs_generators/make_pdf.py`, which fills in the Contents page with real page numbers (a
  plain `soffice --convert-to pdf` leaves it empty). Engine (2026-11-08): **Microsoft Word on
  Windows** when installed (`word_pdf.ps1` — never saves the .docx; always `Quit([ref]0)`), else
  LibreOffice over UNO; `PDF_ENGINE=word|libreoffice` overrides. Word's page breaks differ from
  LibreOffice's, so rebuild all three guides with the same engine. Rebuild all PDFs with
  `python docs/docs_generators/make_pdf.py`. Commit the .pdf with its .docx, always together.
  **Copy `templates/make_pdf.py` and `templates/word_pdf.ps1` unchanged** into `docs/docs_generators/`
  (standard 1.4.0); a project with its own older PDF step (for example a Word-only one that skips the PDF
  on a Mac) moves to the templates the next time its docs are touched.
- **Hardware test checklist** (`docs/test-checklist/`), for any project that talks to hardware: printable
  test sheets, one PDF per supported operating system plus a combined one, in
  `docs/published/<Project>_Test_Checklist_*.pdf`. The items live in `checklist_data.py`;
  `python docs/test-checklist/build.py` prints them to PDF with headless Chromium via Playwright — on
  Windows the installed Microsoft Edge, so only `pip install playwright` is needed (no browser download);
  `CHECKLIST_BROWSER=msedge|chrome|chromium` overrides. **Update the checklist in the same commit whenever
  a feature, UI label, message, command or install step changes**, and keep its ★ items in step with the
  project's "Unverified on hardware" list in CLAUDE.md (AUDIT-TRAIL.md, §3) — the build fails if a ★ item's
  quoted CLAUDE.md line no longer exists (move settled lines to "Verified", then drop the ★).
- **Every guide is published as both .docx and a printable .pdf** — see WORKFLOW.md §5 for the one
  rebuild command (`python docs/build_all.py`, template in `templates/build_all.py`) and the drift guard.

### Manuals on the web (every project whose manuals are public — DECIDED 2026-12-12)
The guides run to hundreds of pages, so nobody should have to print them to read them. Every project whose
manuals are public publishes them as **one web page that is always current**, readable on a computer, a
phone or a tablet; the PDFs remain as an **optional download** for anyone who wants paper.

- **How:** copy `templates/build_reader.py` to `docs/build_reader.py` and `templates/pages.yml` to
  `.github/workflows/pages.yml`, and git-ignore `docs/reader/`. Nothing in either file is project-specific.
  The reader is built from the same chapter JSON and `docs/CHANGELOG.md` as the Word/PDF guides (P13 — one
  source), on every push to `main`, and published with GitHub Pages at `https://<owner>.github.io/<repo>/`.
  It is never committed, so it can never drift.
- **What the reader does by itself:** it finds every `docs/<guide>/chapters/` (no list to keep up to date —
  projects differ in how many guides they have); orders them Installation Guide, User Manual, Programming
  Guide, then any other guides alphabetically, Change Log last; offers each guide's PDF from
  `docs/published/` as a download when it exists; searches every guide at once; prints one section at a
  time; works offline once opened (it can be added to a phone's home screen); and uses Look B. An optional
  `docs/reader.json` sets the display name (`{"project": "My App"}`) or a guide's title.
- **One-time owner step per repository:** on github.com, **Settings → Pages → Source: GitHub Actions**.
- **Which projects publish:**
  - Public repository → publishes its own reader (above).
  - Private code with public manuals → the reader is published from the owner's shared public manuals
    repository, not from the private one (GitHub Pages from a private repository needs a paid plan, and the
    site would be public anyway). The private repository's workflow builds the reader and pushes it there
    with a deploy key kept in the repository's secrets; set this up with the owner per project.
  - Private project (the owner's own use) → **nothing is published**. Build the reader locally
    (`python docs/build_reader.py`, open `docs/reader/index.html`) if a browser copy is wanted.
- **Help menu — every program, every time (DECIDED 2026-12-12, standard 1.3.1).** Every program with a
  window has a **visible Help** in its main window: a **Help** menu at the right end of the menu bar, or —
  when the window has no menu bar — a **Help ▾** button at the top right (for example at the right end of a
  tab row). It holds, in this order:
  1. **User Manual (online)** — opens the web reader in the default browser. A private project (nothing
     published) opens its local reader or the User Manual PDF installed with the program instead.
  2. **What's new** — opens the Change Log section of the same reader (its anchor is `#cl-1`).
  3. **About <program>** — name, version, copyright and license (GPL notice where it applies).
  The addresses are named constants in one place in the code (for example `AppInfo.ManualUrl` and
  `WhatsNewUrl`). The README links to the web manual near the top. Opening the manual is the program's only
  reason to touch the internet for manuals; everything else keeps working offline.
- **It cannot be forgotten:** every program carries a test that fails the build when the Help menu or button,
  or any of its three entries, is missing, and when the manual address changes by accident (see QA.md, "Help
  menu test"). The user manual's tour chapter describes the Help menu, and the hardware test checklist has a
  step that opens each entry.

### Screenshots: a shot list and one command that retakes them (DECIDED 2026-12-12, standard 1.3.2)
Pictures of the program go stale the moment a window changes, and nobody remembers which ones. So every
project that puts pictures in its guides keeps them **listed, generated and retaken with the change**:

- **Shot list.** Every picture in every guide is one row in `docs/internal/screenshots/shotlist.json`: the
  file name, the guide and chapter that use it, what it must show, and its **kind**:
  - **AUTO** — the program itself, running on fixture or demo data; made by the capture command.
  - **LIVE** — needs real hardware or a real account (a radio connected, a live network); the owner captures it.
  - **PHOTO** — a photograph of hardware, or another program's or the operating system's window
    (installer prompts, Device Manager); the owner captures it.
  A readable `docs/internal/SCREENSHOT_SHOTLIST.md` is generated from it, listing the owner's LIVE and PHOTO
  captures first.
- **One command retakes every AUTO picture** from the real program:
  `python docs/screenshots/capture.py` (all) or `… capture.py <name>` (one). It starts the program in a
  developer-only screenshot mode that opens the window with fixture or demo data, waits until it has
  drawn, saves the PNG and exits. Fixture data only — never the owner's real cards, logs, call signs of
  other people, addresses or tokens. On Linux and in CI it runs under a virtual display (Xvfb); STACK-DOTNET
  says how for Avalonia.
- **The capture command cannot see the owner's data** (standard 1.4.0). Fixture data is not enough on its
  own: the program also reads its settings, history, logs and recordings from the user's folders, and any
  of them can end up in a picture. So the command runs the program with the home folder and every
  settings/data folder pointed at a new throw-away folder — **created before the program starts** — and
  with that folder as the current directory. Where the operating system does not let a command redirect
  those folders (Windows, macOS), the command refuses to run and says to use Linux (WSL on Windows). Found
  2026-12-12 (CHANGELOG 1.4.0): one capture would have shown the owner's own activity history, and another,
  run from the repository, wrote log files into the repository itself (STACK-DOTNET says why).
- **Retake with the change.** A PR that changes how a window looks retakes that window's AUTO pictures in
  the same PR (and says which in its description); a new window adds its row to the shot list in the same
  PR as the window. LIVE and PHOTO rows it affects are marked "retake" for the owner.
- **Never silently missing.** A guide whose picture file does not exist yet shows the house placeholder
  (Look B) naming the shot, and the docs check (`build_all.py --check`) prints every missing or "retake"
  row — as a list, not a failure, so work is never blocked waiting for a photo.
- **Before a release** run the capture command and look at the changed pictures (QA.md).

### Chapters grouped by subject, with gap numbering (every multi-chapter guide — standing rule, 2026-12-07)
Chapters are grouped by **subject**, not by the order features were built, and the numbering is set up
once so new chapters slot into their group with no renumbering.

- **Why:** a manual whose chapters were appended in build order scattered related features twenty chapters
  apart; readers had to "chase all over the place". The thing that keeps re-scattering a manual is the
  append-at-the-end habit, so the fix is a self-maintaining numbering scheme plus an insertion discipline.
- **Group chapters into Parts by subject** (for example: Getting Started · Operating · Logging · Digital
  Modes · Remote & Networking · Station Tools · Reference). Reference chapters (Settings, Troubleshooting &
  FAQ, Glossary, Keyboard, Files, Licenses) always come last.
- **Number with gaps.** `build.py` prints chapter numbers by sorted position, so a chapter's `order` value and
  filename prefix only need to *sort*. Give each Part a base range (Part 1 = 100s, Part 2 = 200s…) and space
  chapters within it (110, 120, 130…). A new chapter takes a free slot inside its Part (e.g. 125) — no other
  file is renumbered, and the printed numbers still come out 1, 2, 3….
- **Insertion discipline:** a new feature's chapter goes into the right Part's range, never appended at the end.
  A new category claims a new base range.
- **Preserve each chapter file's formatting when renumbering:** change only the `order` line (and the filename,
  with `git mv`); never round-trip the JSON through a pretty-printer — it reflows the file into a huge
  spurious diff and defeats git's rename detection.
- **Fix cross-references** ("the next chapter covers…") when a chapter moves.
- **Retrofit existing projects** the next time their docs are touched — but bring the proposed Part-by-Part
  layout to the owner for approval **before** moving files; the grouping is a judgment call.

### The `docs/` folder (every repository — same layout)
- `docs/docs_generators/style.py` — the one shared house style, imported by every guide's `build.py`.
- `docs/installation-guide/`, `docs/user-manual/`, `docs/programming-guide/` — one pipeline each: a
  `build.py` plus `chapters/*.json` (the source of truth) and the generated Markdown mirror. The
  Installation Guide and User Manual carry screenshots; the Programming Guide is a code book with none.
- `docs/published/` — the finished `.docx`/`.pdf` deliverables, tracked in git.
- `docs/CHANGELOG.md` — the change diary (AUDIT-TRAIL.md, §1).
- `docs/build_all.py` — the one rebuild command and drift guard.
- `docs/internal/screenshots/` — the guide pictures and `shotlist.json`; `docs/screenshots/capture.py`
  retakes the AUTO ones (see "Screenshots" above).
- `docs/build_reader.py` — the web reader generator (template; public manuals only), with
  `.github/workflows/pages.yml`; its output `docs/reader/` is git-ignored.
- `docs/internal/` — engineering material users don't need: `audit/` (the findings ledger, `FINDINGS.md`),
  `reference/` (specification PDFs, a capabilities inventory), testing checklists, planning and design
  notes, and a short `docs/internal/README.md` saying "none of this ships to users".
- `docs/README.md` documents the layout.
- At the repository root: only `README.md`, `CLAUDE.md`, `LICENSE` and the code. **No hand-written root
  `UserManual.md`** — the generated User Manual is the only manual (a duplicate gets written twice and
  checked never).
- Moving docs into this layout in an existing repository: use `git mv` to keep history, update every
  reference to the moved files, and git-ignore `docs/**/__pycache__`.
