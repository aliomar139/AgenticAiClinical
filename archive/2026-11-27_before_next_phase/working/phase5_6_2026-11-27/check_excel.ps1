$ErrorActionPreference = 'Stop'
$phase56Root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$phase56Excel = $null
$phase56Book = $null
$phase56Checks = @()
try {
    Write-Output 'Starting native Excel validation'
    $phase56Excel = New-Object -ComObject Excel.Application
    $phase56Excel.Visible = $false
    $phase56Excel.DisplayAlerts = $false
    $phase56Excel.AskToUpdateLinks = $false
    foreach ($phase56Name in @('Full_taxonomy.xlsx','Taxonomy_By_Category.xlsx')) {
        $phase56Book = $phase56Excel.Workbooks.Open((Join-Path $phase56Root "Agentic_AI_Clinical/$phase56Name"), 0, $true)
        $phase56Tab = if ($phase56Name -eq 'Full_taxonomy.xlsx') { 'Overview' } else { 'Summary' }
        $phase56Selected = $phase56Book.Worksheets.Item($phase56Tab).Range('B4').Value2
        $phase56Pending = $phase56Book.Worksheets.Item($phase56Tab).Range('B5').Value2
        if ($phase56Selected -ne 85 -or $phase56Pending -ne 0) { throw "Unexpected summary in $phase56Name" }
        $phase56Checks += @{workbook=$phase56Name;opened_in_native_excel=$true;included_reports=$phase56Selected;pending=$phase56Pending;sheets=$phase56Book.Worksheets.Count}
        $phase56Book.Close($false)
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($phase56Book)
        $phase56Book = $null
    }
    $phase56Scratch = Join-Path $PSScriptRoot 'previews/Category_recalculation_check.xlsx'
    Copy-Item -LiteralPath (Join-Path $phase56Root 'Agentic_AI_Clinical/Taxonomy_By_Category.xlsx') -Destination $phase56Scratch -Force
    $phase56Book = $phase56Excel.Workbooks.Open($phase56Scratch, 0, $false)
    $phase56Sheet = $phase56Book.Worksheets.Item('D1 Clinical purpose')
    $phase56Before = $phase56Sheet.Range('C7').Value2
    $phase56Original = $phase56Sheet.Range('C23').Value2
    $phase56Sheet.Range('C23').Value2 = 'Recalculation test only'
    $phase56Excel.CalculateFull()
    $phase56Changed = $phase56Sheet.Range('C7').Value2
    $phase56Sheet.Range('C23').Value2 = $phase56Original
    $phase56Excel.CalculateFull()
    $phase56Restored = $phase56Sheet.Range('C7').Value2
    if ($phase56Changed -ne ($phase56Before - 1) -or $phase56Restored -ne $phase56Before) { throw 'Formula recalculation test failed' }
    $phase56Result = @{native_excel_version=$phase56Excel.Version;workbooks=$phase56Checks;formula_test=@{sheet='D1 Clinical purpose';frequency_cell='C7';changed_input='C23';before=$phase56Before;changed=$phase56Changed;restored=$phase56Restored;scope='Disposable copy only; packaged files opened read-only'}}
    $phase56Result | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'native_excel_validation.json') -Encoding UTF8
    Write-Output ($phase56Result | ConvertTo-Json -Depth 6)
} finally {
    if ($null -ne $phase56Book) { $phase56Book.Close($false); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($phase56Book) }
    if ($null -ne $phase56Excel) { $phase56Excel.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($phase56Excel) }
}
