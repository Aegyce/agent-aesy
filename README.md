# Aesy

[![English (current)](https://img.shields.io/badge/English-8C2F39?style=flat-square)](README.md) [![简体中文 (available)](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-555555?style=flat-square)](README.zh-CN.md)

This repository maintains **Aesy**, the built-in general-purpose agent (`kind = "general"`, version `1.0`) for [Aegyce OS](https://github.com/Aegyce/Aegyce) ([aegyce.com](https://aegyce.com)). When `Requirement` cannot match a specialized domain agent for a task, it delegates execution to Aesy.

Aesy is distributed primarily in Aegyce's signed **`.agt`** agent package format (`aegyce-agent/1`, version `1.0`) via [GitHub Releases](https://github.com/Aegyce/agent-aesy/releases), indexed with official trust roots and cross-AI `.agt` usage documentation in [Aegyce Marketplace](https://github.com/Aegyce/aegyce-marketplace). Standalone reusable skill bundles are also kept under [`plugins/`](plugins/) directly in this repository.

## Release Distribution (.agt)

Signed `.agt` release packages are published on [GitHub Releases](https://github.com/Aegyce/agent-aesy/releases) and tracked under [`packaging/dist/`](packaging/dist/):

- **Package archive**: [`packaging/dist/aesy-1.0.agt`](packaging/dist/aesy-1.0.agt) (deterministic ZIP `.agt` bundle with `META-INF/descriptor.pb`, `META-INF/manifest.json`, and RFC 5652 CMS signature)
- **Integrity checksum**: [`packaging/dist/aesy-1.0.agt.sha256`](packaging/dist/aesy-1.0.agt.sha256)
- **Publisher trust metadata**: [`packaging/dist/official-publisher-ca.pem`](packaging/dist/official-publisher-ca.pem) and [`packaging/dist/official-publisher-crl.pem`](packaging/dist/official-publisher-crl.pem)

After downloading `aesy-1.0.agt` and `aesy-1.0.agt.sha256` from [GitHub Releases](https://github.com/Aegyce/agent-aesy/releases), verify integrity and inspect or verify the `.agt` bundle before importing it in Aegyce OS via `/agents` or `agt`:

```bash
sha256sum -c aesy-1.0.agt.sha256
agt inspect aesy-1.0.agt
agt verify aesy-1.0.agt
```

To verify against a local publisher trust directory (such as `trust/` from [Aegyce Marketplace](https://github.com/Aegyce/aegyce-marketplace)), pass `--trust-dir <trust-dir>` to `agt verify`. To reuse the `.agt` bundle outside Aegyce OS, see the [Using `.agt` Packages with Other AI Tools](https://github.com/Aegyce/aegyce-marketplace/blob/main/docs/using-agt-with-other-ai-tools.md) guide.

## Source Layout (package/)

The `.agt` package source tree lives under [`package/`](package/) (see also [`package/README.md`](package/README.md)) and is defined by [`package/agent.toml`](package/agent.toml):

- **Manifest**: `schema_version = "aegyce-agent/1"`, `agent_id = "aesy"`, `version = "1.0"`, `kind = "general"`, managed runtime **Python `3.12`**
- **Knowledge**: [`package/knowledge/index.toml`](package/knowledge/index.toml) indexing [`package/knowledge/gongwen-guidelines.md`](package/knowledge/gongwen-guidelines.md) (GB/T 9704—2012 statutory types, structure, and formatting rules)
- **Memory**: [`package/memory/schema.toml`](package/memory/schema.toml) defining `aegyce-memory/1` fields (`task_summary`, `domain`, `constraints_observed`)
- **Rules**: Base rules in [`package/rules/AGENT.md`](package/rules/AGENT.md) and conditional Gongwen drafting rules in [`package/rules/conditional/gongwen.md`](package/rules/conditional/gongwen.md)
- **Assets**: Agent icon in [`package/assets/icon.svg`](package/assets/icon.svg)

### Built-in Skills

| Skill | Entry | Summary |
| --- | --- | --- |
| `general-analysis` | [`SKILL.md`](package/skills/general-analysis/SKILL.md) | Compare options and synthesize technical evidence. |
| `gongwen-drafting` | [`SKILL.md`](package/skills/gongwen-drafting/SKILL.md) | Draft and review Chinese official documents under GB/T 9704—2012. |
| `system-inspection` | [`SKILL.md`](package/skills/system-inspection/SKILL.md) | Inspect visible system resources and status in read-only mode. |
| `web-research` | [`SKILL.md`](package/skills/web-research/SKILL.md) | Search current sources, fetch pages, and cite supporting evidence. |
| `workspace-coding` | [`SKILL.md`](package/skills/workspace-coding/SKILL.md) | Inspect and edit workspace files, execute scripts, and verify results. |

### Built-in Tools

The Aesy `1.0` `.agt` package bundles three tools running on managed Python `3.12` (accepting CLI arguments or JSON input and returning structured JSON):

| Tool Directory | Tool Name | Entry | Summary |
| --- | --- | --- | --- |
| `py-exec` | `python_run` | [`tool.toml`](package/tools/py-exec/tool.toml) | Execute Python code or a workspace script with a 60-second timeout. |
| `sys-inspect` | `sys_inspect` | [`tool.toml`](package/tools/sys-inspect/tool.toml) | Read visible system overview or targeted diagnostics (`overview`, `cpu`, `memory`, `disk`, `network`, `processes`, `tools`, `all`). |
| `workspace` | `workspace_fs` | [`tool.toml`](package/tools/workspace/tool.toml) | List, read, write, and search UTF-8 files under `/workspace`. |

When authorized for a delegated task, the Aegyce execution service also supplies `web_search`, `web_fetch`, and `run_command`.

## Standalone Reusable Skill Bundles

In addition to the signed `.agt` package above, this repository retains self-contained reusable skill bundles under [`plugins/`](plugins/):

### Reusable Skills

| Capability Package | Plugin ID | Version | Entry | Summary |
| --- | --- | --- | --- | --- |
| `computer-technical-language` | `aesy-computer-technical-language` | `0.3.4` | [`SKILL.md`](plugins/computer-technical-language/skills/computer-technical-language/SKILL.md) · [`plugin.json`](plugins/computer-technical-language/plugin.json) | Draft, revise, and review computing documentation, architecture specs, code comments, and technical responses with consistent terminology and natural readability while preserving facts, conditions, and uncertainty. |
| `studio-portrait` | `aesy-studio-portrait` | `0.1.1` | [`SKILL.md`](plugins/studio-portrait/skills/studio-portrait/SKILL.md) · [`plugin.json`](plugins/studio-portrait/plugin.json) | Create and refine studio business portraits from original photos while preserving facial features and expressions, standardizing formal attire, studio lighting, natural skin detail, and dark blue-gray background depth (includes Python `3.12` image dimension helper [`inspect_image.py`](plugins/studio-portrait/skills/studio-portrait/scripts/inspect_image.py)). |

### MCP Integrations

No MCP integrations are currently provided.

### Standalone Reusable Tools

No standalone reusable tool plugins are currently provided outside the Aesy `1.0` `.agt` package ([`package/tools/`](package/tools/)) and the bundled inspection helper inside `studio-portrait`.

### Component Reuse

Other AI tools can reuse Aesy either by unpacking the signed `.agt` release package (see [Aegyce Marketplace — Using `.agt` Packages with Other AI Tools](https://github.com/Aegyce/aegyce-marketplace/blob/main/docs/using-agt-with-other-ai-tools.md)) or by loading the standalone skill bundles directly from [`plugins/`](plugins/). Whether and how components load depends on the formats and interfaces supported by the host AI tool.

## License

Original materials are licensed under [CC BY-NC 4.0](LICENSE). Commercial use requires [separate written permission](COMMERCIAL-LICENSE.md).
