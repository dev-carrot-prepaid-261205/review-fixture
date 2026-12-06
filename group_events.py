"""Group fixture event names by repository."""


def group_events(events):
    by_repo = {}
    for repo, event_name in events:
        by_repo.setdefault(repo, []).append(event_name)
    return by_repo
