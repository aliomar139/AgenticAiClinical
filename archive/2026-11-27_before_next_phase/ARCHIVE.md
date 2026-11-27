# Checkpoints, archives and recovery

`version_pre_edit/` is the reference checkpoint requested by the user. Repository cleanup leaves every file inside it untouched. It stays ignored and outside commits.

The older archive sits inside this workspace at `AgenticAiClinical_Archive/`, also ignored. Earlier records describe a former sibling location; that path is historical. Its archive README and `Reorganization_2026-11-14.csv` identify original files and hashes.

| Local archive folder | Contents |
| --- | --- |
| `2026-11-14_pre_38/` | Previous 130-report workspace in its original layout. |
| `legacy_history/` | The 26 older archive folders. |
| `2026-11-14_before_local_links/` | Supplied 38-report package before workbook-link edits and renaming. |
| `2026-11-14_package_wrapper/` | Remaining original package wrapper and doctor files. |

Dated `working/**/backup/` folders preserve intermediate research changes. They stay local and ignored, along with full-text caches, previews, `outputs/` and `tmp/`. Retain a workspace backup to recover any of these files; a Git clone will not include them.

Everything under `Agentic_AI_Clinical/`, including packaged PDFs, is eligible for Git tracking. PDFs, PNGs and compressed exports outside that submission folder remain local and ignored. [LOCAL_ASSETS.csv](LOCAL_ASSETS.csv) lists their exact relative paths, sizes and SHA-256 hashes. Restore files from your own backup at those paths, then run `python scripts/check_repository.py --local`. The inventory records identity; it is not a backup or a download service.

For older archive verification, run `python scripts/check_repository.py --archive` with all local sources restored. The checker accepts the current archive path and falls back to the former sibling location. Two inaccessible legacy LibreOffice temporary directories remain outside the older checksum verification, and the archive documents dependency junctions separately.

No published commits were rewritten. Previously committed binaries remain in Git history even after their removal from the current index. The earlier project is also available at commit `f807fbf`; for example, `git show f807fbf:README.md`. Restore historical work in a separate workspace when old scripts require their original relative paths.
