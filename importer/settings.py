"""Settings of the customer CSV importer, read once when the module is imported."""

from __future__ import annotations

import os
from pathlib import Path

import yaml

_DEFAULT_CONFIG = Path(__file__).resolve().parent.parent / "config" / "importer.yaml"
CONFIG_PATH = Path(os.environ.get("IMPORTER_CONFIG", str(_DEFAULT_CONFIG)))


def _load(path: Path) -> dict:
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


_config = _load(CONFIG_PATH)

INBOX_DIR = Path(_config.get("inbox_dir", "/srv/reports/inbox"))
DELIMITER: str = _config.get("delimiter", ",")
ENCODING: str = _config.get("encoding", "utf-8")
SKIP_DUPLICATE_ROWS: bool = bool(_config.get("skip_duplicate_rows", False))
BATCH_SIZE: int = int(_config.get("batch_size", 500))
NOTIFY: str | None = _config.get("notify")

# A dry run writes nothing and only counts the rows it would insert. It is on unless
# IMPORTER_DRY_RUN is set to "0".
DRY_RUN: bool = os.environ.get("IMPORTER_DRY_RUN", "1") != "0"
