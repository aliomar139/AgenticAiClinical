# Earlier versions and recovery

The archive moved outside the repository on 14 November 2026 to this sibling folder:

```text
Desktop/
  AgenticAiClinical/          current repository
  AgenticAiClinical_Archive/  previous workspace and older material
```

Keep that sibling folder in your workspace backup. It is separate from Git and will not travel with a clone or push.

`2026-11-14_pre_38/` preserves the previous 130-report workspace in its original layout, including papers, outputs, research tools and the earlier README. `legacy_history/` contains the 26 older archive folders. `2026-11-14_before_local_links/` preserves the supplied 38-study package before workbook-link edits and renaming. `2026-11-14_package_wrapper/` preserves the remaining original package wrapper and doctor files.

The archive's README and `Reorganization_2026-11-14.csv` locate earlier files and their hashes. Historical paths beginning `archive/` now begin `../AgenticAiClinical_Archive/`. Paths beginning `SLR_Dr_Hazimi_FINAL_38/` describe the former package; its pre-edit copy is under `2026-11-14_before_local_links/`. The later `Local_Links_and_Layout_2026-11-14.json` records workbook edits and PDF renames.

Run `python scripts/check_repository.py --archive` to verify the original archived files. Two legacy LibreOffice temporary directories could not be enumerated or hashed; they remain preserved. Six dependency junctions still refer to the installed tooling cache and are documented separately.

The committed earlier project remains available at `f807fbf`. For example:

```powershell
git show f807fbf:README.md
```

No existing commits were rewritten. Git history retains previously committed material; the external archive also holds local-only files that Git never stored. Copy a complete historical snapshot into a separate workspace to resume its old generators with the expected relative paths.
