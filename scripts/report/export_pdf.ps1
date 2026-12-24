# Pass 2 of the PDF export: open the TOC-updated document read-only and export the PDF.
# Do NOT run Fields.Update / TOC.Update here again: the updated document already has the
# table of contents, and a second update would add a second copy.
# Usage: powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/report/export_pdf.ps1 `
#          -doc "C:/Users/.../Temp/fcopy_final_out.docx" -pdf "C:/Users/.../Temp/fcopy_plain.pdf"
param([string]$doc, [string]$pdf)
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $d = $word.Documents.Open($doc, $false, $true, $false)
    $d.ExportAsFixedFormat($pdf, 17)
    Write-Output ("PDF exported: $pdf  pages=" + $d.ComputeStatistics(2))
    $d.Close($false)
} finally {
    $word.Quit()
}
