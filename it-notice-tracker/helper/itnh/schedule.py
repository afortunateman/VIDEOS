"""When is the next sync due? Catches up on a slot missed while the PC was off."""
from __future__ import annotations

from datetime import datetime, timedelta


def last_slot(now: datetime, times: list[str]) -> datetime | None:
    slots = []
    for t in times:
        try:
            hh, mm = (int(x) for x in t.strip().split(":"))
        except ValueError:
            continue
        for day in (now.date(), now.date() - timedelta(days=1)):
            slots.append(datetime(day.year, day.month, day.day, hh, mm))
    past = [s for s in slots if s <= now]
    return max(past) if past else None


def is_due(now: datetime, times: list[str], last_run_ts: float | None) -> bool:
    slot = last_slot(now, times)
    if slot is None:
        return False
    return last_run_ts is None or datetime.fromtimestamp(last_run_ts) < slot
