"""
Home station and 44Net lab build plan — Word + PDF builder.

The Markdown file beside this script is the source of truth; this renders it in the shared
KE4CON house style (docs/docs_generators/style.py) as a .docx, then prints the .docx to PDF with
the standard's make_pdf.py (Word on Windows, LibreOffice elsewhere). Never edit the .docx or .pdf
by hand — change the Markdown and run this again.

Run:  python docs/internal/planning/build_home_plan.py
  -> writes Home_Station_and_44Net_Build_Plan.docx and .pdf beside the Markdown
Env:  GUIDE_NO_PDF=1 skips the PDF.

Handles exactly the Markdown the plan uses: "# " title, "## " headings, "> " lead block,
paragraphs, "- " bullets (with indented continuation lines), "| " tables, ``` code blocks,
**bold**, `code` and ~~struck~~ text.
"""
import datetime
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.abspath(os.path.join(HERE, "..", "..", "docs_generators"))
sys.path.insert(0, GEN)
import style as S  # noqa: E402
import make_pdf  # noqa: E402

SOURCE = os.path.join(HERE, "home-station-and-44net-build-plan.md")
OUT_DOCX = os.path.join(HERE, "Home_Station_and_44Net_Build_Plan.docx")
TITLE = "Home Station and 44Net Lab — Build Plan"


def inline(text):
    """Markdown inline -> style.add_runs parts. ~~struck~~ is shown plainly (its meaning is in the words)."""
    return S.parse_inline(re.sub(r"~~(.+?)~~", r"\1", text.strip()))


def table_rows(lines):
    rows = []
    for ln in lines:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            continue  # the |---|---| separator line
        rows.append(cells)
    return rows[0], rows[1:]


def widths_for(headers, rows):
    """Share 6.5 inches by the longest text in each column (a short column never gets under 0.8 in)."""
    longest = [max(len(r[i]) if i < len(r) else 0 for r in [headers] + rows) for i in range(len(headers))]
    longest = [max(n, 6) for n in longest]
    total = sum(longest)
    raw = [max(0.8, 6.5 * n / total) for n in longest]
    scale = 6.5 / sum(raw)
    return [S.Inches(w * scale) for w in raw]


def render(doc, lines):
    i, para = 0, []

    def flush():
        if para:
            S.body(doc, inline(" ".join(para)))
            para.clear()

    while i < len(lines):
        ln = lines[i]
        if ln.startswith("# "):
            flush(); i += 1; continue  # the title is on the cover
        if ln.startswith("## "):
            flush(); S.h1(doc, ln[3:].strip()); i += 1; continue
        if ln.startswith("```"):
            flush(); block = []; i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                block.append(lines[i]); i += 1
            S.code_block(doc, block); i += 1; continue
        if ln.startswith(">"):
            flush(); block = []
            while i < len(lines) and lines[i].startswith(">"):
                block.append(lines[i].lstrip(">").strip()); i += 1
            text = " ".join(block)
            S.callout(doc, "note", "ABOUT THIS PLAN", inline(text))
            continue
        if ln.startswith("|"):
            flush(); block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i]); i += 1
            headers, rows = table_rows(block)
            widths = widths_for(headers, rows)
            tbl = S.table(doc, headers, [[inline(c) for c in r] for r in rows], widths)
            for col, w in zip(tbl.columns, widths):
                col.width = w  # the grid widths too, or LibreOffice draws equal columns
            continue
        if ln.startswith("- "):
            flush(); items = []
            while i < len(lines) and (lines[i].startswith("- ") or (lines[i].startswith("  ") and items)):
                if lines[i].startswith("- "):
                    items.append(lines[i][2:].strip())
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            S.bullets(doc, [inline(t) for t in items])
            continue
        if not ln.strip():
            flush(); i += 1; continue
        para.append(ln.strip()); i += 1
    flush()


def main():
    with open(SOURCE, encoding="utf-8") as f:
        lines = f.read().splitlines()
    doc = S.new_document(
        header_title=f"Project AROC — {TITLE}",
        header_sub="Internal planning · KE4CON Amateur Radio Operations Center",
        footer_left="Project AROC  ·  KE4CON Technical Library and Engineering System",
    )
    S.cover(
        doc,
        kicker="PROJECT AROC",
        big_title="Home Station & 44Net Lab",
        subtitle="Build Plan",
        doc_kind="INTERNAL PLANNING",
        version="Planned — not built",
        tagline="Build with Purpose. Document with Precision. Learn without End.",
        author="James  ·  KE4CON",
        date_str=datetime.date.today().strftime("%B %d, %Y"),
    )
    render(doc, lines)
    doc.save(OUT_DOCX)
    print(f"  Word:     {OUT_DOCX}")
    if not os.environ.get("GUIDE_NO_PDF"):
        make_pdf.convert([OUT_DOCX])


if __name__ == "__main__":
    main()
