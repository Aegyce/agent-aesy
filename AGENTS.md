# Aesy Agent 维护约定

本仓库维护完整的 Aegyce 通用 Agent Aesy。Aesy 承接 Requirement 在未匹配到领域 Agent 时委派的工作。其中可复用的组件按能力包放入 `plugins/<capability>/`，每个目录以 `plugin.json` 声明独立插件。

- 仓库以完整 Agent 为单位维护，插件按独立安装需求划分。需要单独安装的 Skill 使用独立插件；需要配合使用的多个 Skill、MCP 集成或工具可组成同一插件，不默认打包 Agent 的全部能力。
- 每个插件内的 Skill 放在 `skills/<skill-name>/`，名称在包内唯一；MCP 配置按需放在插件根目录的 `mcp.json`。接入方式取决于运行插件的 AI 工具所支持的格式和接口。
- 技术表达遵循 `plugins/computer-technical-language/skills/computer-technical-language/SKILL.md`。修改 Skill 时保留原有事实、条件与范围；仅审查时不改动目标材料。
- 发布内容须自包含，不依赖父项目、仓库外符号链接或本机绝对路径。目录移动或独立克隆后仍应可用；不得打包用户工作、记忆、运行状态、凭据或临时授权。
- README 默认使用英文，译文使用独立文件；标题下单独设置语言徽章导航条，仅链接已有版本并突出当前语言，正文各自使用一种语言。先介绍 Agent 类型与职责，再按 Skill、MCP、工具等类别设章节；每项列名称、入口和一句话简介，尚未提供的类别注明当前状态，新增类别按实际内容组织。
- 所有 Aegyce 仓库的 `docs/` 只面向外部用户，存放使用说明、用户配置、FAQ 与故障排查等内容；不得包含任何开发过程信息，包括内部设计讨论、开发计划、实现过程、测试记录、发布凭据配置和维护记录。此类材料保存在 Aegyce 内部资料中。
- 能力说明须写清哪些组件可供其他 AI 工具使用，以及相应的使用条件；README 不列具体 AI 产品的安装或调用示例，不声称未经验证的兼容性。
- Aesy 主体以签名 `.agt` 能力包（`package/` 与 `packaging/dist/aesy-<major>.<minor>.agt`）通过 GitHub Releases（由 `.github/workflows/release-agt.yml` 响应 `v*` 标签触发）分发，并在 `Aegyce/aegyce-marketplace` 的 `catalog.json` 登记精确 SHA-256 与 Release 坐标；`plugins/` 下的独立 Skill 集合采用 `aesy-<capability>` 命名并记录各自版本。能力更新不改变 Agent 运行身份或权限。
- 每个 Skill 的图标须体现自身功能，不能用 Agent 标识或仅换色的通用图标替代；跨语言 Skill 不以单一语言字形或国旗限定功能。相关任务检查视觉居中、小尺寸辨识度、资源与引用的一致性。图标存放于各 Skill 的 `assets/`；内容变更时更新带内容摘要的文件名及引用，单 Skill 插件可复用，市场副本由同步流程生成。
- 插件内部标识使用小写；显示名称采用 `<Agent>:<capability>`，保留 Agent 正式名称的大小写，如 `Aesy:computer-technical-language`，并明确实际能力。
- 每个可独立分发的插件携带完整 `LICENSE` 和 `COMMERCIAL-LICENSE.md`；与仓库根目录保持一致，包内引用不得依赖包外文件。
- 原创内容统一采用 CC BY-NC 4.0；商业用途须另行取得版权所有者的书面授权。保留完整许可证、商业授权说明与 README 英文许可声明；第三方内容遵循原许可。
- 发布前检查插件清单、Skill 元数据、引用和许可证，并验证 AI 工具能否发现和加载插件，以及仓库迁移后这些功能是否正常。未实现的能力不建立空目录或写入能力清单。
