"""Writes the monthly report file of one account."""

from __future__ import annotations

import csv
import gzip
import io
from collections.abc import Iterable

COMPRESS_REPORTS = False

HEADER = ["account", "month", "invoice", "amount_cents"]


def _csv_bytes(rows: Iterable[dict]) -> bytes:
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(HEADER)
    for row in rows:
        writer.writerow([row["account"], row["month"], row["invoice"], row["amount_cents"]])
    return buf.getvalue().encode("utf-8")


def export_report(rows: Iterable[dict], path: str) -> str:
    """Writes the report of `rows` and returns the path of the file written."""
    data = _csv_bytes(rows)
    if COMPRESS_REPORTS:
        target = path + ".gz"
        with gzip.open(target, "wb") as f:
            f.write(data)
        return target
    with open(path, "wb") as f:
        f.write(data)
    return path
