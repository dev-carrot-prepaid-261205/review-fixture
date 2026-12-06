from group_events import group_events


def test_groups_events_and_preserves_their_order():
    assert group_events([("docs", "open"), ("api", "close"), ("docs", "sync")]) == {
        "docs": ["open", "sync"],
        "api": ["close"],
    }
