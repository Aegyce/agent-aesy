"""Bounded file operations inside the mounted workspace."""

import codecs
import fnmatch
import os
from pathlib import Path
import secrets
import stat
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from tool_io import LIMIT, Parser, encode, fit_text, run_tool
from workspace_paths import ROOT, directory, regular_file, resolve


def entries(path, pattern):
    pending = [path]
    found = []
    used = 0
    scanned = 0
    while pending:
        current = pending.pop()
        with directory(current) as fd, os.scandir(fd) as children:
            for child in children:
                scanned += 1
                if scanned > 4096:
                    return {"entries": sorted(found), "truncated": True}
                relative = (current / child.name).relative_to(path)
                if pattern is None or fnmatch.fnmatchcase(child.name, pattern):
                    name = str(relative)
                    used += len(encode(name)) + 1
                    if used > LIMIT - 128:
                        return {"entries": sorted(found), "truncated": True}
                    found.append(name)
                if pattern is not None and child.is_dir(follow_symlinks=False):
                    pending.append(current / child.name)
    return {"entries": sorted(found), "truncated": False}


def write(path, text):
    if path == ROOT or text is None:
        raise ValueError("write requires a file path and content")
    data = text.encode("utf-8")
    if len(data) > LIMIT:
        raise ValueError("content exceeds 48 KiB")
    with directory(path.parent) as parent:
        try:
            previous = os.stat(path.name, dir_fd=parent, follow_symlinks=False)
        except FileNotFoundError:
            previous = None
        if previous and not stat.S_ISREG(previous.st_mode):
            raise ValueError("expected a regular file")
        temp = ".aesy-" + secrets.token_hex(16)
        fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666, dir_fd=parent)
        try:
            with os.fdopen(fd, "wb") as stream:
                if previous:
                    os.fchmod(stream.fileno(), previous.st_mode & 0o777)
                stream.write(data)
            os.replace(temp, path.name, src_dir_fd=parent, dst_dir_fd=parent)
        finally:
            try:
                os.unlink(temp, dir_fd=parent)
            except FileNotFoundError:
                pass
    return {"bytes_written": len(data)}


def handle(args):
    path = resolve(args.path)
    if args.op == "write":
        return write(path, args.content)
    if args.op == "read":
        with regular_file(path) as stream:
            raw = stream.read(LIMIT + 1)
        # Decode only complete UTF-8 characters at the preview boundary.
        decoder = codecs.getincrementaldecoder("utf-8")()
        text = decoder.decode(raw[:LIMIT], final=len(raw) <= LIMIT)
        content, clipped = fit_text(text, LIMIT - 64)
        return {"content": content, "truncated": clipped or len(raw) > LIMIT}
    if args.op == "search" and not args.pattern:
        raise ValueError("search requires a filename pattern")
    return entries(path, args.pattern if args.op == "search" else None)


if __name__ == "__main__":
    parser = Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--op", choices=("list", "read", "write", "search"), required=True)
    parser.add_argument("--path", required=True)
    parser.add_argument("--pattern")
    parser.add_argument("--content")
    sys.exit(run_tool(parser, handle))
