# Repository maintenance

The 31 October 2026 cleanup separates current deliverables from duplicate exports and historical material.

- Current report and source files: [outputs guide](../../outputs/README.md).
- File moves and integrity fingerprints: [cleanup log](Repository_Cleanup_2026-10-31.json).
- Navigation groups now contain links; figures and tables each have one stored copy.
- Professor reference PDFs and the original doctor template are under [docs/reference/](../../docs/reference/README.md).

Superseded charts, copied browsing files, old local PRISMA history and retired generators are preserved in archive/repository_cleanup_2026-10-31/. That archive is local-only and ignored by Git; retain it when transferring the workspace. Earlier tracked versions also remain available in repository history.

The current PDF, extraction workbooks, historical pilot workbook and structured selection records were preserved. Navigation links in source-record Markdown were updated without changing their non-link text.

Run `python scripts/check_repository.py` from the repository root to check local navigation, group indexes and protected-file fingerprints. Rebuild/report commands are listed in [research/tools/prisma/](../tools/prisma/README.md).

Output footprint after cleanup: 183 files / 35.5 MiB before; 101 files / 16.9 MiB afterward. The increase over the initial move-only count is new navigation and validation documentation.

## Obsolete-file pass

A second pass retired nine obsolete files from active locations: duplicated historical report lists, a superseded audit, old workspace/check records and the generator that recreated them. Their snapshots remain under archive/obsolete_files_2026-10-31/. The original search exports, screening workbooks, eligibility evidence and structured decision register remain available.

One byte-identical professor reference and two disposable Python caches were removed. [The decision log](Obsolete_File_Cleanup_2026-10-31.json) records every action and the fingerprints of 495 preserved research/source files. Current workbook and PDF bytes are unchanged.
