"""Safe read-only system inspection tool for Aesy."""

from itertools import islice
import os
from pathlib import Path
import shutil
import socket
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from tool_io import Parser, run_tool


def read_uptime():
    """Read /proc/uptime and return uptime and idle seconds."""
    path = Path("/proc/uptime")
    try:
        parts = path.read_text(encoding="utf-8").strip().split()
        if len(parts) < 2:
            return {"error": "unexpected /proc/uptime format"}
        return {
            "uptime_seconds": float(parts[0]),
            "idle_seconds": float(parts[1]),
        }
    except OSError as exc:
        return {"error": str(exc)}
    except ValueError as exc:
        return {"error": f"parse error: {exc}"}


def read_loadavg():
    """Read /proc/loadavg and return load averages and scheduling counters."""
    path = Path("/proc/loadavg")
    try:
        parts = path.read_text(encoding="utf-8").strip().split()
        if len(parts) < 5:
            return {"error": "unexpected /proc/loadavg format"}
        return {
            "load_1m": float(parts[0]),
            "load_5m": float(parts[1]),
            "load_15m": float(parts[2]),
            "runnable_entities": parts[3],
            "last_pid": int(parts[4]),
        }
    except OSError as exc:
        return {"error": str(exc)}
    except ValueError as exc:
        return {"error": f"parse error: {exc}"}


def read_meminfo():
    """Read /proc/meminfo and return selected memory metrics in KiB."""
    wanted = {
        "MemTotal": "mem_total_kib",
        "MemFree": "mem_free_kib",
        "MemAvailable": "mem_available_kib",
        "Buffers": "buffers_kib",
        "Cached": "cached_kib",
        "SwapTotal": "swap_total_kib",
        "SwapFree": "swap_free_kib",
    }
    path = Path("/proc/meminfo")
    try:
        result = {"unit": "kib"}
        for line in path.read_text(encoding="utf-8").splitlines():
            if ":" not in line:
                continue
            key, rest = line.split(":", 1)
            target = wanted.get(key.strip())
            if target is None:
                continue
            value_tokens = rest.strip().split()
            if value_tokens:
                result[target] = int(value_tokens[0])
        return result
    except OSError as exc:
        return {"error": str(exc)}
    except ValueError as exc:
        return {"error": f"parse error: {exc}"}


def read_root_filesystem():
    """Read root filesystem capacity via os.statvfs('/')."""
    try:
        stat = os.statvfs("/")
        block_size = stat.f_frsize or stat.f_bsize
        total_bytes = stat.f_blocks * block_size
        free_bytes = stat.f_bfree * block_size
        available_bytes = stat.f_bavail * block_size
        used_bytes = total_bytes - free_bytes
        used_percent = round((used_bytes / total_bytes) * 100.0, 2) if total_bytes > 0 else 0.0
        return {
            "path": "/",
            "block_size": stat.f_bsize,
            "fragment_size": stat.f_frsize,
            "total_bytes": total_bytes,
            "free_bytes": free_bytes,
            "available_bytes": available_bytes,
            "used_bytes": used_bytes,
            "used_percent": used_percent,
        }
    except OSError as exc:
        return {"error": str(exc)}


def read_uname():
    """Read OS and kernel release metadata via os.uname()."""
    info = os.uname()
    return {
        "sysname": info.sysname,
        "nodename": info.nodename,
        "release": info.release,
        "version": info.version,
        "machine": info.machine,
    }


def collect_inspection():
    """Collect all read-only system inspection sections into a JSON-serializable dict."""
    return {
        "schema_version": "sys-inspect/1",
        "uname": read_uname(),
        "uptime": read_uptime(),
        "loadavg": read_loadavg(),
        "meminfo": read_meminfo(),
        "root_filesystem": read_root_filesystem(),
    }


def cpu():
    return {"logical_cpus": os.cpu_count(), "available_cpus": len(os.sched_getaffinity(0)),
            "architecture": os.uname().machine, "loadavg": read_loadavg()}


def network():
    interfaces = socket.if_nameindex()
    return {"interfaces": [{"index": index, "name": name} for index, name in interfaces[:64]],
            "truncated": len(interfaces) > 64}


def processes():
    rows = []
    with os.scandir("/proc") as proc:
        pids = (entry.name for entry in proc if entry.name.isdecimal())
        for pid in islice(pids, 65):
            try:
                name = (Path("/proc") / pid / "comm").read_bytes()[:64].decode("utf-8", "replace")
            except (FileNotFoundError, PermissionError):
                continue
            rows.append({"pid": int(pid), "name": name.rstrip("\n")})
        truncated = len(rows) > 64 or next(pids, None) is not None
    return {"processes": sorted(rows[:64], key=lambda row: row["pid"]), "truncated": truncated}


def tools():
    return {name: shutil.which(name) for name in
            ("python3.12", "sh", "bash", "df", "ip", "ps", "lsblk", "systemctl", "git")}


SECTIONS = {"overview": collect_inspection, "cpu": cpu, "memory": read_meminfo,
            "disk": read_root_filesystem, "network": network, "processes": processes, "tools": tools}


def inspect_section(name):
    try:
        return SECTIONS[name]()
    except OSError as error:
        return {"error": str(error)}


def handle(args):
    if args.section == "all":
        return {name: inspect_section(name) for name in SECTIONS}
    return inspect_section(args.section)


if __name__ == "__main__":
    parser = Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--section", choices=[*SECTIONS, "all"], default="overview")
    sys.exit(run_tool(parser, handle))
