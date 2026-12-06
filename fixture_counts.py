"""Count fixture events while retaining their first-seen order."""

from collections import Counter


def format_counts(events):
    return [f"{event}: {count}" for event, count in Counter(events).items()]
