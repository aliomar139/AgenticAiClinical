"""Resolve frozen inputs for the historical 38-report atlas and audits."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def historical_source(path):
    path = Path(path).resolve()
    work = ROOT / 'working/legacy_refresh_2026-11-27'
    manifest = work / 'refresh_manifest.json'
    if manifest.exists():
        for row in json.loads(manifest.read_text(encoding='utf-8')):
            if path == (ROOT / row['path']).resolve():
                backup = (ROOT / row['backup']).resolve()
                assert backup.is_relative_to(work / 'backup'), row['backup']
                assert hashlib.sha256(backup.read_bytes()).hexdigest() == row['original_sha256'], row['path']
                return backup
    return path
