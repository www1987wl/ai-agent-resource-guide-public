---
name: agent-resource-finder
description: 发现、核验和调用可信的 Agent、Skill 或 Prompt，并在用户要求时更新项目资源清单。适用于寻找现成工作流、比较候选、检查上游更新或为具体任务选用已有 Agent。
---

# Agent 资源发现与调用

在本项目中输入 `$agent-resource-finder 找一个能做【任务】的 Agent，并用它完成【交付物】`。只需维护清单时，输入 `$agent-resource-finder 查找或更新【类别】资源，写入本项目清单`。

## 查找、验证、执行

1. 先查仓库根目录的调用清单。有合适资源时直接核对其入口。需要找新资源时，按任务用两三个具体词搜索，例如 `patent prior art`、`market research` 或 `literature review`。在本机 PowerShell 可运行 `npx.cmd --yes skills find 'literature review'`。用 `gh search repos 'patent search mcp' --limit 8` 补查独立 Agent，用 `gh search code 'market research' --filename SKILL.md --limit 8` 补查指令源码。缺少 CLI 时用 GitHub 或 skills.sh 网页搜索。[Vercel Find Skills](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) · [GitHub CLI 搜索](https://cli.github.com/manual/gh_search)
2. 比较两三个候选，打开原作者的 `SKILL.md`、Prompt 源码或工作流示例。优先看能否完成交付物、其依赖本机是否具备、结果能否追溯；目录排名只作发现线索。对选中的入口，用一个公开小样例验证能够取得所需证据或输出。记录是通过原生客户端实测、按源码复用流程，还是只核对了文档。
3. 有已配置的原生入口时直接调用；否则提取其核心流程，用当前工具完成任务。交付结果并附实际采用的源码和核验范围。用户只要求找资源时，给出首选、备选和最短调用方式。
4. 收到维护请求时，更新调用清单的对应行，写明发布者、用途、入口、依赖和最新验证情况。升级已有项目 Skill 前先比较本地改动和上游差异。Vercel 管理的 Skill 可先运行 `npx.cmd --yes skills check`，确认目标后用 `npx.cmd --yes skills update <名称>`。独立 Agent 按仓库自己的版本和部署说明更新。[Skills CLI 命令](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

## 共享资源清单

先读取[调用清单](../../../Agent与Skill调用清单.md)，按任务选择已调查入口。维护时使用清单中的跨设备更新规则。

## 搜索验证样例

2026-12-11 用「找适合文献综述的可复用工作流」试跑发现阶段。`skills find 'literature review'` 返回 DeerFlow 和 Ai2 Asta；用 GitHub API 定位并读取了两份真实 `SKILL.md`。DeerFlow 明确以 arXiv 为检索源，适合技术主题初筛；Ai2 的报告流程依赖 Asta 论文检索与元数据入口；中文多来源任务可从 Codex 套件的分阶段指令起步。这个样例验证了候选搜索、定位和适用性比较。
