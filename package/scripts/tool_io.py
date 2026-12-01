"""Command-line and JSON interfaces for the packaged Python tools."""

import argparse
import json
import sys

LIMIT = 48 * 1024


def encode(value):
    return json.dumps(value, ensure_ascii=True, separators=(",", ":")).encode("ascii")


def fit_text(value, budget):
    """Fit a JSON string including quotes and escapes into a byte budget."""
    if len(encode(value)) <= budget:
        return value, False
    low, high = 0, len(value)
    while low < high:
        middle = (low + high + 1) // 2
        if len(encode(value[:middle])) <= budget:
            low = middle
        else:
            high = middle - 1
    return value[:low], True


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def run_tool(parser, handle):
    """Use the same argument validation for CLI flags and a JSON object on stdin."""
    try:
        argv = sys.argv[1:]
        if not argv and not sys.stdin.isatty():
            raw = sys.stdin.buffer.read(LIMIT + 1)
            if len(raw) > LIMIT:
                raise ValueError("request exceeds 48 KiB")
            if raw.strip():
                request = json.loads(raw)
                if not isinstance(request, dict):
                    raise ValueError("expected a JSON object")
                for key, value in request.items():
                    if not key.isidentifier():
                        raise ValueError("invalid argument name")
                    if not isinstance(value, str):
                        raise ValueError(f"{key} must be a string")
                    argv.append(f"--{key}={value}")
        result = encode(handle(parser.parse_args(argv)))
        if len(result) + 1 > LIMIT:
            raise ValueError("result exceeds 48 KiB")
    except (ValueError, OSError, RuntimeError) as error:
        print(encode({"error": str(error)[:512]}).decode())
        return 1
    sys.stdout.buffer.write(result + b"\n")
    return 0
