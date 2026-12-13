# Print guide .docx files to PDF with Microsoft Word (Windows only).
# KE4CON Engineering Standard template — copy unchanged into docs/docs_generators/ beside make_pdf.py.
# Called by make_pdf.py; usage:  powershell -NoProfile -ExecutionPolicy Bypass -File word_pdf.ps1 a.docx [b.docx ...]
#
# Word opens each file hidden, fills in the Contents page (the TOC field python-docx
# leaves without page numbers), exports <name>.pdf beside it, and closes WITHOUT saving — the .docx
# is never changed. PDF-only touches, matching the LibreOffice path:
#   * the "Contents" heading is not listed inside its own table of contents;
#   * level-2 entries (sections) are indented under their chapter.
# Prints "PDF: <path>" per file written; exits 1 if any file failed.
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Paths)

$ErrorActionPreference = 'Stop'
$wdExportFormatPDF = 17
$wdStatisticPages = 2
$wdFieldTOC = 13
$TocBookmark = 'PdfTocBody'
$MaxFieldsToScan = 50
$failed = 0

$word = New-Object -ComObject Word.Application
try {
    $word.Visible = $false
    $word.DisplayAlerts = 0   # wdAlertsNone
    foreach ($path in $Paths) {
        $docx = (Resolve-Path -LiteralPath $path).Path
        $pdf = [System.IO.Path]::ChangeExtension($docx, '.pdf')
        $doc = $null
        try {
            # Open(FileName, ConfirmConversions, ReadOnly, AddToRecentFiles). Not read-only: Word refuses
            # in-memory edits ("Cannot edit Range") on a read-only document. Still never saved (Close(0)).
            $doc = $word.Documents.Open($docx, $false, $false, $false)
            # Sections indented under chapters (style change lives only in this unsaved copy).
            $doc.Styles.Item('TOC 2').ParagraphFormat.LeftIndent = 14   # points
            # Keep the "Contents" heading out of its own list: bookmark everything after the TOC and add
            # the \b switch so the field only collects headings inside that bookmark. (Deleting the entry
            # afterwards fails: with \h every entry is a HYPERLINK field and Word refuses — "Cannot edit Range".)
            # Index the Fields collection instead of foreach-ing it: the guides have hundreds of fields and
            # walking them all over COM took minutes. The guides' one TOC field is among the first few.
            $count = [Math]::Min($doc.Fields.Count, $MaxFieldsToScan)
            for ($i = 1; $i -le $count; $i++) {
                $field = $doc.Fields.Item($i)
                if ($field.Type -ne $wdFieldTOC) { continue }
                $body = $doc.Range($field.Result.End, $doc.Content.End)
                $doc.Bookmarks.Add($TocBookmark, $body) | Out-Null
                $code = $field.Code.Text
                if ($code -notmatch '\\b ') { $field.Code.Text = $code.TrimEnd() + " \b $TocBookmark " }
                break
            }
            foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
            # Twice, so page numbers settle after the Contents page itself takes up room.
            foreach ($i in 1..2) {
                $doc.Repaginate()
                foreach ($toc in $doc.TablesOfContents) { $toc.UpdatePageNumbers() }
            }
            $doc.ExportAsFixedFormat($pdf, $wdExportFormatPDF)
            Write-Output ("  PDF:      {0}  ({1} pages, Word)" -f $pdf, $doc.ComputeStatistics($wdStatisticPages))
        }
        catch {
            $failed++
            Write-Output "  PDF FAILED for ${docx}: $($_.Exception.Message)"
        }
        finally {
            if ($doc -ne $null) { $doc.Close(0) }   # wdDoNotSaveChanges
        }
    }
}
finally {
    # Quit(wdDoNotSaveChanges). A bare Quit() can SAVE still-open documents when alerts are off and
    # an earlier Close failed — seen 2026-11-08: a failed run rewrote its test .docx on the way out.
    $doNotSave = 0   # Application.Quit takes its argument by reference from PowerShell
    $word.Quit([ref]$doNotSave)
    [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($word)
}
exit $(if ($failed -gt 0) { 1 } else { 0 })
