from datetime import datetime

from itnh.schedule import is_due


def test_schedule_catches_up_missed_slot():
    times = ["10:00", "16:00"]
    now = datetime(2026, 12, 8, 11, 30)
    assert is_due(now, times, None)
    assert is_due(now, times, datetime(2026, 12, 8, 9, 0).timestamp())        # missed 10:00
    assert not is_due(now, times, datetime(2026, 12, 8, 10, 5).timestamp())   # already ran
    assert is_due(datetime(2026, 12, 9, 8, 0), times, datetime(2026, 12, 8, 10, 5).timestamp())  # PC was off at 16:00
