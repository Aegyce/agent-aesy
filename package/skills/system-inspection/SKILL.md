---
name: system-inspection
description: Inspect system health, resource usage, network interfaces, processes and installed tools visible to Aesy.
---

# System inspection

Call `sys_inspect` with the section that answers the question. The default `overview` returns kernel metadata, uptime, load averages, memory and root filesystem capacity. Choose `cpu`, `memory`, `disk`, `network`, `processes` or `tools` for a narrower check. Use `all` when multiple sections are needed together.

Report the observed values with units and identify any truncated list or unavailable metric. When a diagnostic needs more detail, use `run_command` to run a targeted read-only command in the execution sandbox.
