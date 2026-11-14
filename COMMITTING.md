# Commit and push

The current branch is `main`; the configured remote is `origin`. The published history has been preserved, so this change can be committed and pushed normally.

From the repo root:

```powershell
python scripts/check_repository.py
git diff --check
git add -A
git diff --cached --check
git diff --cached --stat
git commit -m "Adopt 38-study review and link local paper PDFs"
git push origin main
```

Expect removal of the earlier tracked research folders and addition of the current numbered folders and PDFs. The old workspace is backed up outside the repo and remains in previous commits. `git add -A` is necessary to record both removals and additions. Even if earlier changes are already staged, run it again to include the latest renamed files and workbook edits before committing.

The sibling archive, temporary files and Office lock files are excluded from this change. Review the staged summary before committing. Do not amend or force-push the earlier shared commits for this reorganization.
