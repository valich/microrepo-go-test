"""Checks a customer row before the importer loads it."""

from __future__ import annotations

from importer.limits import MAX_ROW_BYTES, REQUIRED_COLUMNS, SUPPORTED_COUNTRIES


class RowRejected(ValueError):
    pass


def check_row(raw: str, row: dict) -> None:
    """Raises RowRejected when the row must not be imported."""
    if len(raw.encode("utf-8")) > MAX_ROW_BYTES:
        raise RowRejected("row too long")
    missing = [c for c in REQUIRED_COLUMNS if not row.get(c)]
    if missing:
        raise RowRejected("missing " + ", ".join(missing))
    if row["country"] not in SUPPORTED_COUNTRIES:
        raise RowRejected("unsupported country " + row["country"])
