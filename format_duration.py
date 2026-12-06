"""Display a non-negative duration in minutes and seconds."""


def format_duration(seconds: int) -> str:
    if seconds < 0:
        raise ValueError("Duration must be non-negative")
    minutes, remainder = divmod(seconds, 60)
    return f"{minutes}:{remainder:02d}"
