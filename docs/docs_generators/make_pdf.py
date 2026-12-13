"""
Printable PDF copies of this project's guides (house doc pipeline).
(KE4CON Engineering Standard — DOCUMENTATION.md, "House doc pipeline". Template: copy this file and
word_pdf.ps1 unchanged into docs/docs_generators/. Origin: CHANGELOG 1.4.0.)

    python docs/docs_generators/make_pdf.py                # every .docx in docs/published/
    python docs/docs_generators/make_pdf.py some.docx ...  # just these

Each guide's build.py calls this automatically after writing its .docx, so the PDF in
docs/published/ always matches the Word file beside it.

Why not a plain `soffice --convert-to pdf`? The guides' Contents page is a Word TOC *field*.
Word fills it in when the file is opened; a plain LibreOffice conversion does not, so the PDF
came out with an empty Contents page (seen 2026-10-18). This script drives LibreOffice through
its UNO interface instead: open the .docx, update every index (twice, so page numbers settle
after the Contents page itself takes up room), then export the PDF.

On Windows with Microsoft Word installed, Word does the job instead (word_pdf.ps1, added
2026-11-08): it updates the same TOC field and exports the PDF, closing the .docx without saving.
Set PDF_ENGINE=libreoffice (or word) to choose. Word's page breaks differ from LibreOffice's (the
User Manual came out 226 pages vs 238), and Word is the closer match: the guides ARE Word files.

Otherwise requires LibreOffice (soffice on PATH, or in its usual Windows/macOS install folder). Its own
Python ("python" inside the LibreOffice program folder) has the `uno` module; on Linux the
python3-uno package provides it for the system Python. If LibreOffice is missing, the .docx is
still built and a warning says the PDF was skipped — Word's File > Save As > PDF gives the same
result by hand.
"""
import glob
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLISHED = os.path.normpath(os.path.join(HERE, "..", "published"))

SOFFICE_CANDIDATES = [
    r"C:\Program Files\LibreOffice\program\soffice.exe",
    r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
    "/Applications/LibreOffice.app/Contents/MacOS/soffice",
]


def find_soffice():
    for name in ("soffice", "libreoffice"):
        path = shutil.which(name)
        if path:
            return path
    return next((p for p in SOFFICE_CANDIDATES if os.path.exists(p)), None)


def _free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _url(path):
    import uno  # noqa: F401  (imported here so a missing module only matters when converting)
    return uno.systemPathToFileUrl(os.path.abspath(path))


def _prop(name, value):
    from com.sun.star.beans import PropertyValue
    p = PropertyValue()
    p.Name, p.Value = name, value
    return p


def _insert_contents(doc):
    """
    LibreOffice drops the .docx's TOC field when it has no cached result (python-docx can't compute
    one), so the Contents page imports empty. Put a real table of contents from the heading outline
    levels (style.py sets them: level 1 chapters, level 2 sections, matching the field's \\o "1-2")
    into the empty paragraph that follows the "Contents" title and its rule line.
    """
    # style.py gives chapter titles (inside the navy/gold title table), front-matter titles and
    # body "h1" sections the same outline level, so a TOC built from outline levels is flat. For
    # the PDF only: push body h1 sections (19 pt Heading 1) down to level 2 and h2 to level 3, so the
    # Contents page lists chapters with their sections indented beneath. Front-matter titles (24 pt)
    # and chapter titles (table cells, which this top-level walk never visits) stay at level 1.
    walk = doc.getText().createEnumeration()
    while walk.hasMoreElements():
        para = walk.nextElement()
        if not para.supportsService("com.sun.star.text.Paragraph"):
            continue
        if para.OutlineLevel == 1 and para.getString().strip() == "Contents":
            para.OutlineLevel = 0  # don't list the Contents page in itself
        elif para.OutlineLevel == 1 and para.CharHeight < 22:
            para.OutlineLevel = 2
        elif para.OutlineLevel == 2:
            para.OutlineLevel = 3
    paragraphs = doc.getText().createEnumeration()
    while paragraphs.hasMoreElements():
        para = paragraphs.nextElement()
        if para.supportsService("com.sun.star.text.Paragraph") and para.getString().strip() == "Contents":
            cursor = doc.getText().createTextCursorByRange(para.getStart())
            cursor.gotoNextParagraph(False)  # the gold rule under the title
            cursor.gotoNextParagraph(False)  # the (now empty) paragraph that held the TOC field
            index = doc.createInstance("com.sun.star.text.ContentIndex")
            index.CreateFromOutline = True
            index.Level = 2
            index.Title = ""
            doc.getText().insertTextContent(cursor, index, False)
            return True
    print("  (no Contents page found — PDF has no table of contents)")
    return False


WORD_SCRIPT = os.path.join(HERE, "word_pdf.ps1")


def word_available():
    """True on Windows when Microsoft Word is installed (its COM class is registered)."""
    if sys.platform != "win32":
        return False
    import winreg
    try:
        winreg.CloseKey(winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, r"Word.Application\CLSID"))
        return True
    except OSError:
        return False


def convert_with_word(docx_paths):
    """Windows: Word fills in the Contents page and exports each PDF (see word_pdf.ps1)."""
    paths = [os.path.abspath(p) for p in docx_paths]
    before = {p: os.path.getmtime(os.path.splitext(p)[0] + ".pdf") if os.path.exists(os.path.splitext(p)[0] + ".pdf") else None
              for p in paths}
    result = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", WORD_SCRIPT, *paths],
                            capture_output=True, text=True, encoding="utf-8", errors="replace")
    for line in (result.stdout + result.stderr).splitlines():
        if line.strip():
            print(line)
    written = []
    for p in paths:
        pdf = os.path.splitext(p)[0] + ".pdf"
        if os.path.exists(pdf) and os.path.getmtime(pdf) != before[p]:
            written.append(pdf)
    if result.returncode != 0 or len(written) != len(paths):
        print("WARNING: Word did not write every PDF (is a PDF open in a viewer, or Word showing a dialog?).")
    return written


def convert(docx_paths, soffice=None):
    """
    Writes <name>.pdf beside each .docx. Returns the PDF paths written.
    Engine: PDF_ENGINE=word|libreoffice overrides; otherwise Word on Windows when installed, else
    LibreOffice. Both fill in the Contents page with real page numbers.
    """
    engine = os.environ.get("PDF_ENGINE", "").strip().lower()
    if engine == "word" or (not engine and word_available()):
        return convert_with_word(docx_paths)
    soffice = soffice or find_soffice()
    if not soffice:
        print("WARNING: LibreOffice not found — PDF skipped. Open the .docx in Word and use "
              "File > Save As > PDF instead.")
        return []
    try:
        import uno
    except ImportError:
        print("WARNING: this Python has no 'uno' module (install python3-uno, or run this script "
              "with LibreOffice's own python) — PDF skipped.")
        return []
    from com.sun.star.connection import NoConnectException

    port = _free_port()
    profile = tempfile.mkdtemp(prefix="lo-pdf-profile-")
    proc = subprocess.Popen([
        soffice, "--headless", "--invisible", "--nologo", "--norestore", "--nodefault",
        f"-env:UserInstallation={_url(profile)}",
        f"--accept=socket,host=127.0.0.1,port={port};urp;",
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    written = []
    try:
        local = uno.getComponentContext()
        resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
        ctx = None
        for _ in range(120):  # LibreOffice can take a while to start the first time
            try:
                ctx = resolver.resolve(f"uno:socket,host=127.0.0.1,port={port};urp;StarOffice.ComponentContext")
                break
            except NoConnectException:
                time.sleep(0.5)
        if ctx is None:
            raise RuntimeError("LibreOffice did not start (no UNO connection after 60 s).")
        desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
        for docx in docx_paths:
            pdf = os.path.splitext(docx)[0] + ".pdf"
            doc = desktop.loadComponentFromURL(_url(docx), "_blank", 0, (_prop("Hidden", True),))
            try:
                if doc.getDocumentIndexes().getCount() == 0:
                    _insert_contents(doc)
                for _ in range(2):
                    indexes = doc.getDocumentIndexes()
                    for i in range(indexes.getCount()):
                        indexes.getByIndex(i).update()
                    doc.refresh()
                doc.storeToURL(_url(pdf), (_prop("FilterName", "writer_pdf_Export"),))
            finally:
                doc.close(True)
            written.append(pdf)
            print(f"  PDF:      {pdf}")
        try:
            desktop.terminate()
        except Exception:  # the bridge drops as soon as LibreOffice exits — expected
            pass
    finally:
        try:
            proc.wait(timeout=30)
        except subprocess.TimeoutExpired:
            proc.kill()
        shutil.rmtree(profile, ignore_errors=True)
    return written


if __name__ == "__main__":
    targets = sys.argv[1:] or sorted(glob.glob(os.path.join(PUBLISHED, "*.docx")))
    targets = [t for t in targets if not os.path.basename(t).startswith("~$")]
    if not targets:
        print("No .docx files to convert.")
        sys.exit(0)
    sys.exit(0 if len(convert(targets)) == len(targets) else 1)
