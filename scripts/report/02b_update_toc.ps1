# Pass 1 of the PDF export: open the report read-only, update all fields and the
# Table of Contents, and save the updated document to a new file.
# Word 16 hangs on this project path, so always give paths in the user's temp folder
# (C:/Users/<name>/AppData/Local/Temp/...), not in the project folder.
# Usage: powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/report/02b_update_toc.ps1 `
#          -doc "C:/Users/.../Temp/fcopy_final.docx" -out "C:/Users/.../Temp/fcopy_final_out.docx"
param([string]$doc, [string]$out)
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $d = $word.Documents.Open($doc, $false, $true, $false)
    $d.Fields.Update() | Out-Null
    $d.TablesOfContents.Item(1).Update()
    $d.SaveAs2($out, 16)
    $d.Close($false)
    Write-Output "TOC updated and saved: $out"
} finally {
    $word.Quit()
}
