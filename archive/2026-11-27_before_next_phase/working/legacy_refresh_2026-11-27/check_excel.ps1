$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$excel = $null
$book = $null
$checks = @()
$tests = @()
try {
    $excel = New-Object -ComObject Excel.Application
    $excel.Visible = $false
    $excel.DisplayAlerts = $false
    $excel.AskToUpdateLinks = $false
    foreach ($name in @('Included_Studies_and_Taxonomy.xlsx','Study_Feature_Extraction_38.xlsx','Study_Taxonomy_Matrix_38.xlsx','Included_Paper_PDF_Links_38.xlsx')) {
        $book = $excel.Workbooks.Open((Join-Path $root "04_Included_Papers/$name"), 0, $true)
        $first = $book.Worksheets.Item(1)
        if ($name -eq 'Study_Feature_Extraction_38.xlsx') {
            if ($first.Range('F1').Value2 -notlike 'P6 (*' -or $first.Range('F5').Value2 -ne 'Not checked') { throw 'Extraction IDs/status mismatch' }
        } elseif ($name -eq 'Study_Taxonomy_Matrix_38.xlsx') {
            if ($first.Range('D1').Value2 -ne 'P6' -or $first.Range('CK2').Value2 -ne 8) { throw 'Matrix ID/count mismatch' }
        } elseif ($name -eq 'Included_Paper_PDF_Links_38.xlsx') {
            if ($first.Range('A5').Value2 -ne 'P6' -or $first.Range('J89').Value2 -ne 'Yes') { throw 'Checklist mismatch' }
        } else {
            if ($first.Range('A2').Value2 -ne 'P6' -or $book.Worksheets.Item(3).Range('F2').Value2 -ne 8) { throw 'Taxonomy mismatch' }
        }
        $checks += @{workbook=$name;opened_read_only=$true;sheets=$book.Worksheets.Count}
        $book.Close($false)
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($book)
        $book = $null
    }
    foreach ($case in @(
        @{name='Included_Studies_and_Taxonomy.xlsx';input_sheet='Taxonomy (14 dimensions)';input='M2';output_sheet='New dimensions D10-D14';output='F2';replacement='Recalculation check';delta=1},
        @{name='Study_Taxonomy_Matrix_38.xlsx';input_sheet='Category matrix (85)';input='D2';output_sheet='Category matrix (85)';output='CK2';replacement='No';delta=-1}
    )) {
        $scratch = Join-Path $PSScriptRoot "previews/Recalculation_$($case.name)"
        Copy-Item -LiteralPath (Join-Path $root "04_Included_Papers/$($case.name)") -Destination $scratch -Force
        $book = $excel.Workbooks.Open($scratch, 0, $false)
        $inputCell = $book.Worksheets.Item($case.input_sheet).Range($case.input)
        $outputCell = $book.Worksheets.Item($case.output_sheet).Range($case.output)
        $original = $inputCell.Value2
        $before = $outputCell.Value2
        $inputCell.Value2 = $case.replacement
        $excel.CalculateFull()
        $changed = $outputCell.Value2
        $inputCell.Value2 = $original
        $excel.CalculateFull()
        $restored = $outputCell.Value2
        if ($changed -ne ($before+$case.delta) -or $restored -ne $before) { throw "Recalculation failed: $($case.name)" }
        $tests += @{workbook=$case.name;input=$case.input;output=$case.output;before=$before;changed=$changed;restored=$restored;scope='Disposable copy only'}
        $book.Close($false)
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($book)
        $book = $null
    }
    $result = @{native_excel_version=$excel.Version;workbooks=$checks;recalculation_tests=$tests}
    $result | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'native_excel_validation.json') -Encoding UTF8
    Write-Output ($result | ConvertTo-Json -Depth 6)
} finally {
    if ($null -ne $book) { $book.Close($false); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($book) }
    if ($null -ne $excel) { $excel.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($excel) }
}
