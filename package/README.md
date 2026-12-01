# Aesy Agent Package

[![English (current)](https://img.shields.io/badge/English-current-8C2F39?style=flat-square)](README.md)

Aesy (`1.0.0`) is the built-in general-purpose agent (`kind = "general"`) for Aegyce OS. When `Requirement` cannot match a specialized domain agent, it delegates execution to Aesy.

## Skills

| Skill | Use |
| --- | --- |
| [General analysis](skills/general-analysis/SKILL.md) | Compare options and synthesize technical evidence. |
| [Gongwen drafting](skills/gongwen-drafting/SKILL.md) | Draft Chinese official documents according to GB/T 9704—2012. |
| [System inspection](skills/system-inspection/SKILL.md) | Diagnose resource usage in the visible system. |
| [Web research](skills/web-research/SKILL.md) | Search for current sources, fetch pages and cite findings. |
| [Workspace coding](skills/workspace-coding/SKILL.md) | Edit workspace files, execute scripts and check results. |

## Tools

The package uses controlled Python 3.12. Its tools accept CLI arguments or a JSON object on standard input and return JSON.

| Tool | Use |
| --- | --- |
| [sys_inspect](tools/sys-inspect/tool.toml) | Read the system overview or select a diagnostic section. |
| [workspace_fs](tools/workspace/tool.toml) | List, read, write and search files under `/workspace`. |
| [python_run](tools/py-exec/tool.toml) | Run code or a workspace script with a 60-second timeout. |

The execution service supplies `web_search`, `web_fetch` and `run_command` when available to the task. See the [agent rules](rules/AGENT.md) for tool selection.

## Knowledge & Memory

- `knowledge/index.toml`: Indexes `knowledge/gongwen-guidelines.md`.
- `memory/schema.toml`: Defines `aegyce-memory/1` structured summary fields (`task_summary`, `domain`, `constraints_observed`).

## License

Licensed under [CC BY-NC 4.0](LICENSE).
