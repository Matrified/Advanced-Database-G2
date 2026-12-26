# Open the report in Word, update the table of contents, and save it as a PDF.
param([string]$Name = 'G2_TT1L_Assignment1_FINAL')
$folder = Join-Path (Split-Path (Split-Path $PSScriptRoot)) 'report'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open((Join-Path $folder "$Name.docx"))
    $doc.Repaginate()
    foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
    $doc.Fields.Update() | Out-Null
    $doc.Save()
    $doc.ExportAsFixedFormat((Join-Path $folder "$Name.pdf"), 17)
    "pages: $($doc.ComputeStatistics(2))"
    $doc.Close($false)
} finally { $word.Quit() }
