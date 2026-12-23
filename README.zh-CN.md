# Aesy

[![简体中文（当前）](https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-8C2F39?style=flat-square)](README.zh-CN.md) [![English (available)](https://img.shields.io/badge/English-555555?style=flat-square)](README.md)

本仓库维护 [Aegyce OS](https://github.com/Aegyce/Aegyce)（[aegyce.com](https://aegyce.com)）的内置通用 Agent **Aesy**（`kind = "general"`，版本 `1.0`）。当 `Requirement` 无法为当前任务匹配到专属领域 Agent 时，由 Aesy 承接执行。

Aesy 主体按照 Aegyce 定义的签名 **`.agt`** 能力包格式（`aegyce-agent/1`，版本 `1.0`）通过 [GitHub Releases](https://github.com/Aegyce/agent-aesy/releases) 分发，并在 [Aegyce Marketplace](https://github.com/Aegyce/aegyce-marketplace) 登记官方目录、公开验签根与跨 AI 工具使用指南；本仓库 [`plugins/`](plugins/) 目录同时保留独立可复用的 Skill 集合。

## .agt 发行包与验证安装

已签名的 `.agt` 交付包发布于 [GitHub Releases](https://github.com/Aegyce/agent-aesy/releases)，并同步保存在 [`packaging/dist/`](packaging/dist/) 目录中：

- **`.agt` 交付包**：[`packaging/dist/aesy-1.0.agt`](packaging/dist/aesy-1.0.agt)（确定性 ZIP 格式，清单与 RFC 5652 CMS 签名绑定至 `META-INF/descriptor.pb` 与 `META-INF/manifest.json`）
- **完整性校验文件**：[`packaging/dist/aesy-1.0.agt.sha256`](packaging/dist/aesy-1.0.agt.sha256)
- **发布者信任元数据**：[`packaging/dist/official-publisher-ca.pem`](packaging/dist/official-publisher-ca.pem) 与 [`packaging/dist/official-publisher-crl.pem`](packaging/dist/official-publisher-crl.pem)

从 [GitHub Releases](https://github.com/Aegyce/agent-aesy/releases) 下载 `aesy-1.0.agt` 与 `aesy-1.0.agt.sha256` 后，可先校验完整性并检查签名，再在 Aegyce OS 中通过 `/agents` 或 `agt` 导入安装：

```bash
sha256sum -c aesy-1.0.agt.sha256
agt inspect aesy-1.0.agt
agt verify aesy-1.0.agt
```

如需对照本地发布者信任目录（例如 [Aegyce Marketplace](https://github.com/Aegyce/aegyce-marketplace) 中的 `trust/`）校验证书链与吊销列表，可为 `agt verify` 追加 `--trust-dir <trust-dir>` 参数。若需在 Aegyce OS 之外复用 `.agt` 能力包，请参阅[在其他 AI 工具中使用 `.agt` 能力包](https://github.com/Aegyce/aegyce-marketplace/blob/main/docs/using-agt-with-other-ai-tools.zh-CN.md)。

## .agt 源码目录结构（package/）

`.agt` 能力包的完整源码位于 [`package/`](package/)（另见 [`package/README.md`](package/README.md)），清单定义于 [`package/agent.toml`](package/agent.toml)：

- **包清单**：`schema_version = "aegyce-agent/1"`，`agent_id = "aesy"`，`version = "1.0"`，`kind = "general"`，受控运行时为 **Python `3.12`**
- **知识库**：[`package/knowledge/index.toml`](package/knowledge/index.toml) 索引 [`package/knowledge/gongwen-guidelines.md`](package/knowledge/gongwen-guidelines.md)（GB/T 9704—2012 法定公文文种、结构要素与版式规范参考）
- **记忆结构**：[`package/memory/schema.toml`](package/memory/schema.toml) 定义 `aegyce-memory/1` 字段（`task_summary`、`domain`、`constraints_observed`）
- **行为规则**：基础规则见 [`package/rules/AGENT.md`](package/rules/AGENT.md)，公文撰写场景按条件加载 [`package/rules/conditional/gongwen.md`](package/rules/conditional/gongwen.md)
- **图标资源**：[`package/assets/icon.svg`](package/assets/icon.svg)

### 内置 Skill

| Skill | 入口 | 职责简介 |
| --- | --- | --- |
| `general-analysis` | [`SKILL.md`](package/skills/general-analysis/SKILL.md) | 对比候选方案并综合整理技术证据。 |
| `gongwen-drafting` | [`SKILL.md`](package/skills/gongwen-drafting/SKILL.md) | 依据 GB/T 9704—2012 起草与审校中文公文。 |
| `system-inspection` | [`SKILL.md`](package/skills/system-inspection/SKILL.md) | 以只读方式核查可见系统资源与运行状态。 |
| `web-research` | [`SKILL.md`](package/skills/web-research/SKILL.md) | 检索最新公开资料、读取网页内容并标注来源依据。 |
| `workspace-coding` | [`SKILL.md`](package/skills/workspace-coding/SKILL.md) | 检查与编辑工作区文件、运行脚本并验证结果。 |

### 内置工具

Aesy `1.0` `.agt` 能力包内置 3 项基于受控 Python `3.12` 的工具（支持命令行参数或标准输入 JSON 调用，并返回结构化 JSON）：

| 工具目录 | 工具标识 | 入口 | 职责简介 |
| --- | --- | --- | --- |
| `py-exec` | `python_run` | [`tool.toml`](package/tools/py-exec/tool.toml) | 在 60 秒超时限制内运行 Python 代码片段或工作区脚本。 |
| `sys-inspect` | `sys_inspect` | [`tool.toml`](package/tools/sys-inspect/tool.toml) | 读取可见系统概览或指定诊断分区（`overview`、`cpu`、`memory`、`disk`、`network`、`processes`、`tools`、`all`）。 |
| `workspace` | `workspace_fs` | [`tool.toml`](package/tools/workspace/tool.toml) | 在 `/workspace` 目录下执行列举、读取、写入与按通配符搜索操作。 |

当委派任务获授相应权限时，Aegyce 执行服务还会提供 `web_search`、`web_fetch` 与 `run_command`。

## 独立可复用 Skill 集合

除上述签名 `.agt` 交付包外，本仓库还在 [`plugins/`](plugins/) 中保留了独立自包含的 Skill 集合：

### 可复用 Skill

| 能力包 | 插件标识 | 版本 | 入口 | 职责简介 |
| --- | --- | --- | --- | --- |
| `computer-technical-language` | `aesy-computer-technical-language` | `0.3.4` | [`SKILL.md`](plugins/computer-technical-language/skills/computer-technical-language/SKILL.md) · [`plugin.json`](plugins/computer-technical-language/plugin.json) | 编写、润色与审查技术文档、架构设计、代码注释与技术答复；统一行业术语、提升自然可读性，同时保留已有事实、条件与不确定性。 |
| `studio-portrait` | `aesy-studio-portrait` | `0.1.1` | [`SKILL.md`](plugins/studio-portrait/skills/studio-portrait/SKILL.md) · [`plugin.json`](plugins/studio-portrait/plugin.json) | 基于用户原始照片制作或定向修正商务影棚肖像；保持本人五官特征与神态，统一正装、影棚布光、自然肤质与深蓝灰背景（附带 Python `3.12` 图像画幅检测脚本 [`inspect_image.py`](plugins/studio-portrait/skills/studio-portrait/scripts/inspect_image.py)）。 |

### MCP 集成

当前尚未提供 MCP 集成。

### 独立可复用工具

除 Aesy `1.0` `.agt` 能力包中的工具（[`package/tools/`](package/tools/)）及 `studio-portrait` 内附的辅助检测脚本外，当前尚未发布独立可复用的工具插件。

### 组件复用说明

其他 AI 工具可通过解包已签名的 `.agt` 发行包来复用 Aesy（详见 [Aegyce Marketplace — 在其他 AI 工具中使用 `.agt` 能力包](https://github.com/Aegyce/aegyce-marketplace/blob/main/docs/using-agt-with-other-ai-tools.zh-CN.md)），也可直接从本仓库读取 [`plugins/`](plugins/) 下的独立 Skill 集合。具体是否可加载及接入方式，取决于目标 AI 工具所支持的格式与接口规范。

## 许可协议

本仓库原创内容采用 [CC BY-NC 4.0](LICENSE) 许可协议。商业用途须另行取得[书面授权](COMMERCIAL-LICENSE.md)。
