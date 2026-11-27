---
name: system-inspection
description: Inspect host runtime status safely in read-only mode via the declarative sys-inspect tool and report structured OS, kernel, memory, load, and root disk metrics.
---

# System Inspection (Read-Only)

Use this skill when checking host health, kernel metadata, uptime, load average, memory headroom, or root filesystem capacity on Aegyce OS.

## Workflow

1. **Invoke `sys-inspect`**: Execute the declarative `sys-inspect` tool (`tools/sys-inspect/inspect.py`) under Python `3.12`. Do not attempt raw shell commands or file writes.
2. **Validate Tool Output**: Parse the returned JSON payload (`schema_version = "sys-inspect/1"`), checking `uname`, `uptime`, `loadavg`, `meminfo`, and `root_filesystem`.
3. **Report Observed Metrics**:
   - Report exact values and units (seconds for uptime, KiB/MiB for memory, bytes and percentage for `/` disk usage, exact `uname` release and machine architecture).
   - If any `/proc` entry or field is unavailable (`null` or error note in the JSON output), report the exact gap rather than estimating values.
