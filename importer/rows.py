"""Reads a customer CSV file and loads its rows into the `customers` table."""

from __future__ import annotations

import csv
import logging
from dataclasses import dataclass
from pathlib import Path

from importer.settings import BATCH_SIZE, DELIMITER, DRY_RUN, ENCODING, SKIP_DUPLICATE_ROWS

log = logging.getLogger(__name__)


@dataclass
class ImportResult:
    read: int = 0
    inserted: int = 0
    skipped: int = 0


def read_rows(path: Path):
    with path.open(encoding=ENCODING, newline="") as f:
        yield from csv.DictReader(f, delimiter=DELIMITER)


def import_file(path: Path, db) -> ImportResult:
    result = ImportResult()
    seen: set[str] = set()
    pending: list[dict] = []
    for row in read_rows(path):
        result.read += 1
        customer_id = row["customer_id"].strip()
        if SKIP_DUPLICATE_ROWS and customer_id in seen:
            result.skipped += 1
            continue
        seen.add(customer_id)
        if DRY_RUN:
            continue
        pending.append(row)
        if len(pending) >= BATCH_SIZE:
            result.inserted += db.insert_many("customers", pending)
            pending.clear()
    if pending:
        result.inserted += db.insert_many("customers", pending)
    log.info("imported %s: %s read, %s inserted, %s skipped", path.name,
             result.read, result.inserted, result.skipped)
    return result
