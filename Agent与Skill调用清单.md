# Agent 与 Skill 调用清单

跨设备共用。初始核验日期：2026-12-11。上游入口和实测范围见各条目。

## 给读取本文件的 Agent

按用户的实际任务匹配下表，优先采用最具体的条目。打开该条目的源码入口，按「调用方式」直接完成任务。原生工具已经配置时可直接调用。标为「源码复用」的条目可以由当前 Agent 阅读并执行工作流。现有条目无法满足任务时，再使用「发现新资源」条目。交付时注明实际使用的条目和来源。

## 按任务选择

| 匹配任务 | 优先使用 | 调用方式与交付 | 可用状态 |
|---|---|---|---|
| 中国专利检索、技术查新、对照已有专利 | [codelzz 中文查新 Prompt](https://github.com/codelzz/cn-patent-skill/blob/main/prompts/prior_art_search.md) | 输入技术方案、检索范围和公开日截止日期。按指令拆分技术特征并检索，使用[国家知识产权局平台](https://pss-system.cponline.cnipa.gov.cn/conventionalSearch)等可访问的数据库核对。交付公开号、公开日、原文链接和特征对照。 | **源码复用**。已核对 Prompt，仓库抓取脚本未实测。 |
| 国际专利、IPC/CPC 分类、引证追踪 | [EPO OPS 现有技术检索 Skill](https://github.com/navisbio/ops-patent-search-mcp/blob/cda0d4fb8eedcccd4309268e9bfa699648f873a6/skills/prior-art-search/SKILL.md) | 输入技术特征、辖区和日期范围。有凭据且已配置时调用 [OPS MCP](https://github.com/navisbio/OPS-patent-search-mcp)，否则用现有检索工具按分类号和引证扩展。交付相关专利、引证及原文。 | **源码复用已实测**。2026-12-11 使用分类、引证、同族和权项流程核对公开专利官方 PDF、XML；现行国家状态仍须用官方登记复核。原生 MCP 1.1.2 用 Node.js ≥22、MCP SDK、Zod 和 EPO OPS OAuth2。MCP SDK 锁定 1.32.1、Zod 4.6.7。 |
| 商业调研、市场规模、产品机会、进入新市场 | [Open Product Researcher](https://github.com/lhstorm/open-product-researcher/blob/1f77ac522822893bbb7d1b95e6b6d499ee5cb401/src/open_deep_research/product_prompts.py) | 输入市场或产品、目标客户和待决策问题。按阶段调查市场、客户、竞争格局和商业模式。交付决策摘要、证据和估算口径。 | **源码复用**。2026-12-11 已用厂商资料验收公开设备比较。原生运行需 Python ≥3.10、LangGraph、模型和搜索后端，独立服务未部署。 |
| 竞品发现、价格和功能横向比较 | [Market Research Agent](https://github.com/sankasuresh/marketresearch/blob/main/graph.py) | 输入目标产品、地区和比较维度。按「发现竞品 → 逐家查证 → 汇总」执行。交付竞品对照表及每项信息的来源链接。 | **源码复用**。已核对工作流源码，独立服务未实测。 |
| 中文或多来源文献检索、精读、综述 | [aaren22 的 Codex 文献综述 Skill 套件](https://github.com/aaren22/literature-review-skill-codex/blob/359ab697d42f1e4765fb2dab38c4971e6344965b/SKILL.md) | 输入研究问题、学科、年份和证据标准。当前会话需能访问网页或数据库。Windows 用 PowerShell 初始化工作台，公开 PDF 可用 curl 与 pdftotext。 | **源码复用实测**。2026-12-11 按检索、获取、精读和综合四个子流程完成一次公开文献调研。初始化脚本、公开 PDF 抽取及 9 篇核心证据通过核验。用户级套件未安装。 |
| arXiv 技术论文综述 | [DeerFlow 文献综述 Skill](https://github.com/bytedance/deer-flow/blob/main/skills/public/systematic-literature-review/SKILL.md) | 输入技术主题和范围，按其 arXiv 检索、分主题整理和引用流程执行。交付主题对照及引用。 | **源码复用**。已核对指令，原生流程未运行。 |
| 公开专利、论文和产品资料复核 | Codex 联网子 Agent | 按公开 EP 号、DOI 或产品型号限量派工，提交原文与适用边界，再由主 Agent 核原文。 | **原生派工实测**。2026-12-11 子 Agent 读取公开专利的 EPO A/B XML，交付权项、日期和技术边界，主 Agent 对照 PDF 通过。需会话开放派工与网页工具，及可访问 EPO Publication Server。公开 CLI 实现见[源码](https://github.com/openai/codex/blob/2c1abc29136970434c414e0fee553365fffb7a8e/codex-rs/core/src/tools/handlers/multi_agents/spawn.rs)和[依赖声明](https://github.com/openai/codex/blob/2c1abc29136970434c414e0fee553365fffb7a8e/codex-rs/core/Cargo.toml)。 |
| 发现新 Agent、Skill 或 Prompt | [本地 agent-resource-finder](.agents/skills/agent-resource-finder/SKILL.md) | 项目中调用 `$agent-resource-finder`，或读取左侧文件。用 [Vercel Find Skills](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) 和 GitHub 搜索发现候选，再查原作者源码。 | **本机已验证发现流程**。`skills find`、`gh search repos` 和 `gh search code` 均已返回候选。 |

## 可复制的调用示例

```text
请读取当前设备的 ai-agent-resource-guide 检出目录下的 Agent与Skill调用清单.md，选择最匹配的条目并按其调用方式直接执行。
任务：【要查什么、范围是什么】
交付：【希望拿到什么】
```

## 调查信源与已调查候选

| 用途 | 查找及核验来源 |
|---|---|
| 发现 Skill、Prompt 和可运行项目 | [Vercel Find Skills](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md)、[GitHub 仓库与源码搜索](https://cli.github.com/manual/gh_search)、[VoltAgent 目录](https://github.com/VoltAgent/awesome-agent-skills)、[GitHub Awesome Copilot](https://github.com/github/awesome-copilot)。以各项目原始指令、代码和使用说明核验。 |
| 专利原文和著录复核 | [国家知识产权局检索系统](https://pss-system.cponline.cnipa.gov.cn/conventionalSearch)、[EPO Espacenet](https://www.epo.org/en/searching-for-patents/technical/espacenet)、[EPO Publication Server](https://data.epo.org/publication-server)。 |
| 已调查的专业 Agent | [分任务候选及证据](candidates.json)保留 Elicit、PaperQA2、Patsnap Eureka IP、PQAI、GPT Researcher、Perplexity Deep Research 的原始来源、可用状态、接入和验收标准。[每周研究记录](REVIEW.md)保留调查结论。 |
| 其他已调查的工作流 | [Ai2 Asta Literature Report](https://github.com/allenai/asta-plugins/blob/main/plugins/asta-tools/skills/literature-report/SKILL.md) 已读指令，需 Asta 论文检索和元数据入口。[n8n 市场调研模板](https://n8n.io/workflows/12236-run-ai-powered-market-research-with-groq-openai-documentero-and-gmail/) 已查工作流说明，运行原版需模型、文档生成和邮件配置。[Perplexity Patents](https://www.perplexity.ai/en-GB/hub/blog/introducing-perplexity-patents) 已核对官方介绍，可用于专利初筛。三者的原生运行尚待验证。 |

## 跨设备同步与更新

各设备以本 GitHub 仓库的 main 分支为准。在各自的检出中执行 `git pull --ff-only` 后读取本文件。负责维护的设备也先同步，按本仓库[发现与核验 Skill](.agents/skills/agent-resource-finder/SKILL.md)调查，只提交有证据的变化。若远端先有新提交，先核对并整合差异，再正常推送。验证结果注明测试日期、使用方式和范围，保留原始信源链接。设备凭据与项目私有材料留在本机。

可交给负责自动更新的设备使用的任务说明：

> 同步本仓库的 origin/main，按[调查与 Git 交接 Prompt](RESEARCH_PROMPT.md)执行，读取 Agent与Skill调用清单.md 和 candidates.json。按现有类别检查上游变化，并用可信来源查找更合适的候选。对有实际变化的条目核对源码、接入和验证证据，更新对应公开条目及研究记录。只有内容变化时提交并正常推送至 main，明确添加经过隐私检查的文件。遇到同步冲突先保留双方变更，解决后再推送。

现有 GitHub Actions 负责模型目录。专业 Agent 研究由承担该任务的设备运行，其他设备同步结果即可。
