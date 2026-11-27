param([string]$InputFile = "", [string]$OutputFile = "")
$ErrorActionPreference = 'Stop'
$phase56Root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$phase56DocPath = if ($InputFile) { (Resolve-Path $InputFile).Path } else { Join-Path $phase56Root 'Agentic_AI_Clinical/paper/paper.docx' }
$phase56PreviewPath = Join-Path $PSScriptRoot 'previews'
New-Item -ItemType Directory -Path $phase56PreviewPath -Force | Out-Null
$phase56PdfPath = if ($OutputFile) { [IO.Path]::GetFullPath($OutputFile) } else { Join-Path $phase56PreviewPath 'paper.pdf' }
$phase56Word = $null
$phase56Document = $null
try {
    Write-Output 'Creating Word automation instance'
    $phase56Word = New-Object -ComObject Word.Application
    $phase56Word.Visible = $false
    $phase56Word.DisplayAlerts = 0
    Write-Output 'Opening manuscript read-only'
    $phase56Document = $phase56Word.Documents.Open($phase56DocPath, $false, $true)
    Write-Output 'Exporting manuscript to PDF'
    $phase56Document.ExportAsFixedFormat($phase56PdfPath, 17)
    Write-Output "Rendered Word document: $($phase56Document.ComputeStatistics(2)) pages; $phase56PdfPath"
} finally {
    if ($null -ne $phase56Document) {
        $phase56Document.Close(0)
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($phase56Document)
    }
    if ($null -ne $phase56Word) {
        $phase56Word.Quit()
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($phase56Word)
    }
}
