"""Totals printed at the foot of a monthly report."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    invoice: str
    amount_cents: int
    internal: bool = False
    note: str = ""


def _is_billable(entry: Entry) -> bool:
    return entry.amount_cents > 0 and not entry.internal


def report_total(entries: Iterable[Entry]) -> int:
    """The amount, in cents, the report bills for the month."""
    return sum(e.amount_cents for e in entries if _is_billable(e))


def billable_count(entries: Iterable[Entry]) -> int:
    """How many lines of the report are billed."""
    return sum(1 for e in entries if _is_billable(e))
