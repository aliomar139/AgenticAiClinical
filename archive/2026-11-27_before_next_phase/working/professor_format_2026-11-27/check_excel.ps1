$ErrorActionPreference = 'Stop'
$taskRoot = 'C:\Users\user\Desktop\AgenticAiClinical'
$taskFile = Join-Path $taskRoot 'Agentic_AI_Clinical\Systematic_Review_Our_Work.xlsx'
$taskData = Get-Content -LiteralPath (Join-Path $taskRoot 'working\professor_format_2026-11-27\carbon_data.json') -Raw | ConvertFrom-Json
$taskExcel = $null
$taskBook = $null
try {
    $taskExcel = New-Object -ComObject Excel.Application
    $taskExcel.Visible = $false
    $taskExcel.DisplayAlerts = $false
    $taskExcel.AutomationSecurity = 3
    $taskBook = $taskExcel.Workbooks.Open($taskFile, 0, $true)
    if ($taskBook.Worksheets.Count -ne 2) { throw 'Expected two worksheets.' }
    $taskResults = @()
    foreach ($taskSpec in $taskData.sheets) {
        $taskSheet = $taskBook.Worksheets.Item($taskSpec.name)
        $taskSheet.Calculate()
        $taskCount = $taskSpec.end - $taskSpec.start
        for ($taskColumn = 6; $taskColumn -lt 6 + $taskCount; $taskColumn++) {
            if ($taskSheet.Cells.Item($taskData.validation, $taskColumn).Value2 -ne $true) {
                throw "Column validation failed on $($taskSpec.name), column $taskColumn."
            }
        }
        $taskCell = $taskSheet.Range('F17')
        $taskOriginal = $taskCell.Value2
        $taskCell.Value2 = 'Invalid code'
        $taskSheet.Calculate()
        if ($taskSheet.Cells.Item($taskData.validation, 6).Value2 -ne $false) { throw 'Invalid input did not fail the column check.' }
        if ($taskCell.Validation.Value -ne $false) { throw 'Invalid input passed dropdown validation.' }
        $taskCell.Value2 = $taskOriginal
        $taskSheet.Calculate()
        if ($taskSheet.Cells.Item($taskData.validation, 6).Value2 -ne $true) { throw 'Restored input did not pass the column check.' }
        $taskResults += [pscustomobject]@{ sheet = $taskSpec.name; reports = $taskCount; native_recalculation = $true; invalid_code_detected = $true; restored_code_passed = $true }
    }
    $taskReport = [pscustomobject]@{ excel_version = $taskExcel.Version; opened_read_only = $taskBook.ReadOnly; sheets = $taskResults }
    $taskReport | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $taskRoot 'working\professor_format_2026-11-27\carbon_native_validation.json') -Encoding UTF8
    $taskReport | ConvertTo-Json -Depth 5
}
finally {
    if ($null -ne $taskBook) { $taskBook.Close($false); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($taskBook) }
    if ($null -ne $taskExcel) { $taskExcel.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($taskExcel) }
}
