"""List the directories containing changed fixture files."""

from pathlib import PurePosixPath


def changed_directories(paths):
    return sorted({str(PurePosixPath(path).parent) for path in paths})
