# Commit and push preparation

The current review selects 85 reports, with selection closed on 27 November 2026. Keep the current workbooks, decision registers, evidence, indexes and public guides together. The older 38-report outputs remain historical snapshots.

## What belongs in the commit

Track the complete `Agentic_AI_Clinical/` submission folder, including all PDFs and other binary files. Also track the numbered project folders' editable documents and data, source indexes, `working/` records and scripts, public documentation, asset inventories and validators. Outside the submission folder, ignore PDFs, PNGs, compressed archives, checkpoints, backups, full-text caches, previews, scratch exports and dependencies. `.gitignore` documents the exact rules. Use `git add -A` without forcing ignored files.

Previously tracked PDFs and PNGs are removed from the index only; their local copies remain. Git shows those paths as deletions in the cleanup commit. This does not remove them from earlier commits or shrink published history. Do not amend shared commits or force-push for this cleanup.

`version_pre_edit/` must remain untouched and untracked. Back it up separately, together with the local source libraries and archives. [LOCAL_ASSETS.csv](LOCAL_ASSETS.csv) records active local asset paths and hashes; [ARCHIVE.md](ARCHIVE.md) explains recovery.

## Review and validate

From the repository root:

```powershell
python scripts/check_repository.py
python scripts/check_repository.py --local
python working/selection_closure_2026-11-27/validate_closure.py
python working/phase3_2026-11-26/validate_phase3.py
python working/phase4_2026-11-27/validate_phase4.py --local
python working/phase5_6_2026-11-27/validate_submission.py
python working/phase5_6_2026-11-27/validate_submission.py --local
git diff --check
git add -A
git diff --cached --check
git diff --cached --stat
git status --short
```

The repository and submission validators' default modes work on a clone without restored local assets. Local checks need the ignored PDFs, backups and render previews; the Phase 3 audit additionally needs its PDF text caches. Install Python dependencies with `python -m pip install -r requirements.txt`. The historical Phase 2 validator predates closure and is not the final-count check.

Inspect the staged summary: expect the complete submission package and additions of current research records, workbooks, SVGs and guides. Outside `Agentic_AI_Clinical/`, confirm no archive, checkpoint, source PDF, PNG, preview, dependency folder or credential file is staged. When ready, commit and push on the existing `main` branch:

```powershell
git commit -m "Prepare 85-report review and keep large assets local"
git push origin main
```

The cleanup task prepares the changes; it does not itself create a commit or push. If the remote has advanced, fetch and reconcile it before pushing. Never use a force push to bypass that review.
