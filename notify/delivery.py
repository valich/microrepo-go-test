"""Delivers finished report files to each customer's webhook."""

from __future__ import annotations

import logging
import time

import requests

log = logging.getLogger(__name__)

MAX_ATTEMPTS = 3
BACKOFF_SECONDS = 30


def deliver_report(url: str, path: str) -> bool:
    """Posts the report file at `path` to `url`; True once the customer's endpoint accepted it."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        with open(path, "rb") as f:
            response = requests.post(url, data=f, timeout=60)
        if response.status_code < 300:
            return True
        log.warning("delivery of %s to %s failed with %s (attempt %s)", path, url,
                    response.status_code, attempt)
        if attempt < MAX_ATTEMPTS:
            time.sleep(BACKOFF_SECONDS * attempt)
    return False
