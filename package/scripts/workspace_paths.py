"""Open resolved workspace paths relative to pinned directory descriptors."""

from contextlib import contextmanager
import os
from pathlib import Path
import stat

ROOT = Path("/workspace")
DIRECTORY = os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY


def resolve(value):
    if not value:
        raise ValueError("expected a workspace path")
    path = (ROOT / value).resolve()
    if not path.is_relative_to(ROOT):
        raise ValueError("path is outside /workspace")
    return path


@contextmanager
def directory(path):
    parts = path.relative_to(ROOT).parts
    fd = os.open(ROOT, DIRECTORY)
    try:
        for part in parts:
            child = os.open(part, DIRECTORY, dir_fd=fd)
            os.close(fd)
            fd = child
        yield fd
    finally:
        os.close(fd)


@contextmanager
def regular_file(path):
    if path == ROOT:
        raise ValueError("expected a regular file")
    with directory(path.parent) as parent:
        fd = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        with os.fdopen(fd, "rb") as stream:
            if not stat.S_ISREG(os.fstat(fd).st_mode):
                raise ValueError("expected a regular file")
            yield stream
