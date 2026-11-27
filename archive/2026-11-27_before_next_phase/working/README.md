# Research records and reproduction

Keep these dated paths stable: workbooks, scripts and evidence registers refer to them. CSV, TSV and JSON records, reports and scripts belong in Git. Backups, PDF text caches, dependencies, workbook roundtrips and previews remain local and ignored.

| Folder | Use |
| --- | --- |
| [phase2_2026-11-26](phase2_2026-11-26/) | Current 85-report membership in `Paper_Registry.csv`, bibliography, eligibility amendment, original screening decisions and retrieval history. |
| [phase3_2026-11-26](phase3_2026-11-26/) | Extraction evidence, analysis, workbook/figure generators and validation. `PHASE3_ANALYSIS.txt` records limitations and corrections. |
| [selection_closure_2026-11-27](selection_closure_2026-11-27/) | Current screening register, 132 closed candidates, final selection summary and closure audit. |
| [phase5_6_2026-11-27](phase5_6_2026-11-27/) | Full manuscript builder, related-review analysis, figures, citation map, packaging manifest, native Office checks and final validation. |
| [phase4_2026-11-27](phase4_2026-11-27/) | Current PRISMA count reconciliation, record ledger, exclusions, verbatim search strategies, methodology evidence map, report generator and validation. |
| [slr_cutoff_2026-11-27](slr_cutoff_2026-11-27/) | Selection of 12 clinical reviews using coverage of at least 5 of the 9 original taxonomy dimensions. |

Use the closure screening register for final candidate decisions; Phase 2 screening records preserve earlier decisions. Do not rerun mutation scripts just to validate the repository: `build_*`, `finalize_*`, `close_selection.py` and patch scripts can overwrite research outputs.

From the repository root, run `python scripts/check_repository.py` for checks that work on a clone. With local PDFs, caches and backups restored, run:

```powershell
python working/phase5_6_2026-11-27/validate_submission.py --local
python scripts/check_repository.py --local
python working/phase4_2026-11-27/validate_phase4.py --local
python working/selection_closure_2026-11-27/validate_closure.py
python working/phase3_2026-11-26/validate_phase3.py
```

Python checks need `openpyxl`; full local validation also needs `pymupdf`. Figure generators use `matplotlib`, `numpy`, `reportlab` and Pillow. The saved `.mjs` workbook scripts require `@oai/artifact-tool` in the original authoring environment; no standalone Node setup is supplied here. The Phase 3 PDF generator also expects Windows Arial fonts. A fresh clone contains the saved workbooks and research records, but does not contain that authoring environment or the source-text caches.

`phase2_2026-11-26/validate_phase2.py` audits the earlier Phase 2 state against its backups. It predates the selection closure and is not the validator for final closure counts.
