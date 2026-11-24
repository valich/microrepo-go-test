"""Removes old report files from the export directory."""

from __future__ import annotations

import datetime as dt
from pathlib import Path


def _retention_days() -> int:
    return 30


def purge_old_reports(export_dir: Path, today: dt.date) -> list[Path]:
    """Deletes the report files of `export_dir` past the retention period and returns them."""
    cutoff = today - dt.timedelta(days=_retention_days())
    removed = []
    for path in sorted(export_dir.glob("*.csv*")):
        written = dt.date.fromtimestamp(path.stat().st_mtime)
        if written < cutoff:
            path.unlink()
            removed.append(path)
    return removed
