"""Run one Python job in the execution service's workspace sandbox."""

import os
from pathlib import Path
import selectors
import signal
import subprocess
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from tool_io import LIMIT, Parser, fit_text, run_tool
from workspace_paths import ROOT, regular_file, resolve


def capture(argv, descriptors):
    deadline = time.monotonic() + 60
    buffers = {"stdout": bytearray(), "stderr": bytearray()}
    truncated = False
    timed_out = False
    with subprocess.Popen(argv, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, start_new_session=True, pass_fds=descriptors) as proc:
        try:
            with selectors.DefaultSelector() as selector:
                selector.register(proc.stdout, selectors.EVENT_READ, "stdout")
                selector.register(proc.stderr, selectors.EVENT_READ, "stderr")
                while selector.get_map():
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise TimeoutError
                    for key, _ in selector.select(remaining):
                        chunk = os.read(key.fd, 16384)
                        if not chunk:
                            selector.unregister(key.fd)
                            continue
                        buf = buffers[key.data]
                        room = LIMIT - len(buf)
                        buf.extend(chunk[:room])
                        truncated |= len(chunk) > room
            proc.wait(timeout=max(0, deadline - time.monotonic()))
        except (TimeoutError, subprocess.TimeoutExpired):
            timed_out = True
        finally:
            if proc.returncode is None:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                proc.wait()
    result = {"exit_code": 124 if timed_out else proc.returncode, "timed_out": timed_out}
    for name, buf in buffers.items():
        result[name], clipped = fit_text(buf.decode("utf-8", "replace"), LIMIT // 2 - 128)
        truncated |= clipped
    result["truncated"] = truncated
    return result


def handle(args):
    if args.code is not None:
        if len(args.code.encode("utf-8")) > LIMIT:
            raise ValueError("code exceeds 48 KiB")
        return capture([sys.executable, "-I", "-c", args.code], ())
    path = resolve(args.script or args.file)
    with regular_file(path) as script:
        # Execute the checked inode while preserving the script path for sibling files.
        fd = script.fileno()
        bootstrap = (
            "import sys\n"
            "sys.argv = sys.argv[1:]\n"
            "__file__ = sys.argv[0]\n"
            f"with open({fd}, 'rb') as _script:\n"
            "    _code = compile(_script.read(), __file__, 'exec')\n"
            "exec(_code)\n"
        )
        return capture([sys.executable, "-I", "-c", bootstrap, str(path)], (fd,))


if __name__ == "__main__":
    parser = Parser(description=__doc__, allow_abbrev=False)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--code")
    source.add_argument("--script")
    source.add_argument("file", nargs="?")
    sys.exit(run_tool(parser, handle))
