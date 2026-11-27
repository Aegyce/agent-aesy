# Aesy Agent Package

Aesy (`1.0.0`) is the built-in general-purpose agent (`kind = "general"`) for Aegyce OS. When `Requirement` cannot match a specialized domain agent, it delegates execution to Aesy.

## Routing & Capabilities

- **Source**: `aegyce/aesy` (`architecture = "aegyce-agent-v1"`)
- **Runtime**: Python `3.12`
- **Routing Domains**: `general`, `analysis`, `gongwen`, `system-inspection`
- **Permissions**: `knowledge.read`, `memory.read`, `system.inspect.readonly` (no raw shell or Bash execution permission)

## Skills

- `general-analysis` (`skills/general-analysis/SKILL.md`): Structured reasoning, technical synthesis, comparison, and root-cause analysis.
- `gongwen-drafting` (`skills/gongwen-drafting/SKILL.md`): Drafting and formatting Chinese official documents in accordance with GB/T 9704—2012.
- `system-inspection` (`skills/system-inspection/SKILL.md`): Safe read-only host inspection using the declarative `sys-inspect` tool.

## Declarative Tools

- `sys-inspect` (`tools/sys-inspect/tool.toml`, `tools/sys-inspect/inspect.py`): Read-only Python `3.12` tool collecting `/proc/uptime`, `/proc/meminfo`, `/proc/loadavg`, `os.statvfs("/")`, and `os.uname()` into structured JSON.

## Knowledge & Memory

- `knowledge/index.toml`: Indexes `knowledge/gongwen-guidelines.md`.
- `memory/schema.toml`: Defines `aegyce-memory/1` structured summary fields (`task_summary`, `domain`, `constraints_observed`).

## License

Licensed under [CC BY-NC 4.0](LICENSE).
