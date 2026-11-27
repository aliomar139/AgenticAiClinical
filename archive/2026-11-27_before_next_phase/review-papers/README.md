# Review source library

[Review_Index.csv](Review_Index.csv) lists 27 clinical review PDFs, their SHA-256 hashes, coverage counts and selection decisions. The comparison retains 12 reviews covering at least 5 of the original 9 dimensions; it excludes 15 below that threshold. R28 is historical context outside this set. See the [comparison guide](../02_Existing_Reviews/README.md).

The original PDFs remain local under their indexed filenames. Git excludes them; a clone includes the index rather than the source documents. Restore PDFs from the workspace backup, keeping these paths so workbook links continue to work. [LOCAL_ASSETS.csv](../LOCAL_ASSETS.csv) provides a shared file inventory.
