# 每周研究记录

最近研究日期：2026-12-09。对应目录核查：2026-12-09T14:38:35+00:00。

- Kilo Nemotron：官方免费目录已确认。Windows 本次最小调用返回相同模型 ID 及 OK。适用范围沿用 README 中 Ubuntu 的短任务记录。独立评测尚未核实到这一具体免费服务配置。建议仅处理公开、容易验收的短任务。
- OpenRouter：官方目录中有 12 个标记免费且输入输出价格均为零的候选。具体账户可用性仍待核实。
- DeepSeek Flash 付费基准：每百万 token，未命中缓存输入和输出在谷时分别为 0.15 和 0.60 美元，峰时分别为 0.30 和 1.20 美元。周末全日谷时。现有调用名对应 DeepSeek-V4.1-Flash-1017。来源：[官方定价](https://api-docs.deepseek.com/quick_start/pricing/)。
- 本周暂未核实到比现有按量方案更适合当前用量的套餐。缺少月用量数据，套餐回本情况待观察。
- 四周试点以首次验收、维护及返工时间、节省时间、高级模型调用量为依据。尚无真实任务样本。

### 2026-12-09 首轮补审

- Groq 已公布 gpt-oss-120b 免费层限额及严格 JSON Schema 支持，候选用途为结构化提取。Artificial Analysis 对 Groq 的 high 配置报告每项 Intelligence Index 任务约 3.3 分钟。账户额度和免费端实测待核。[限额](https://console.groq.com/docs/rate-limits) · [结构化输出](https://console.groq.com/docs/structured-outputs) · [独立评测](https://artificialanalysis.ai/models/gpt-oss-120b/providers/)
- Cloudflare Workers AI 的 gpt-oss-120b 支持函数调用和批处理。Workers Free 共享每日 10,000 Neurons；已有 Workers 项目可优先考察。独立评测仅作模型级参照，尚无本机账户实测。[模型卡](https://developers.cloudflare.com/workers-ai/models/gpt-oss-120b/) · [配额](https://developers.cloudflare.com/workers-ai/platform/pricing/) · [模型评测](https://artificialanalysis.ai/models/gpt-oss-120b)
- 三条 Kilo 免费入口各做一次公开字段提取，统一要求输出商品及数量 JSON，输出上限 256 token。Gemma 4 31B 超时，LFM-3 1.7B 返回空内容，Nemotron 3.5 Lightning 返回截断的 JSON。均保留为仅记录。结果只适用于这个预算和这次请求。[Kilo 目录](https://ai-gateway.kilo.ai/api/v1/models) · [Gemma 非推理配置评测](https://artificialanalysis.ai/models/gemma-4-31b-non-reasoning) · [Lightning 评测](https://artificialanalysis.ai/models/nemotron-3-5-lightning)

### 2026-12-11 北京时间｜按需加刊

**购买判断**　现阶段继续用本机 Kilo 和 DeepSeek Flash；只有重复出现的复杂代码任务值得单独比较 Amazon Ergo。以下价格均为美元。

- **Amazon Ergo 1.0，付费观察。** AWS 于 12 月 1 日发布，Bedrock 全球跨区域标准价每百万输入／输出 token 为 1／3 美元。Artificial Analysis 报告 Terminal-Bench 4.1 成绩为 49%。假设每个代码任务用 5 万未缓存输入、1 万输出，Ergo 为 0.08 美元，DeepSeek Flash 为 0.0135–0.027 美元。若真实任务能少一次返工，可能值得按量试用；当前没有两者同题同工具的本机比较。[AWS 模型卡](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html) · [定价](https://aws.amazon.com/products/ergo/pricing/) · [独立评测](https://artificialanalysis.ai/models/amazon-ergo/) · [DeepSeek 定价](https://api-docs.deepseek.com/quick_start/pricing/)
- **Tinsel Alpha，免费线索待核。** OpenRouter 的 12 月 4 日模型页列出免费输入输出、工具调用与结构化输出，服务商可能留存输入输出。本次本机请求官方 models API 返回 474 个条目，其中没有对应 ID；暂不分配。此次核对没有使用 API key 发起推理。[产品页](https://openrouter.ai/stealth/tinsel-alpha/) · [使用条件](https://openrouter.ai/stealth) · [实时目录](https://openrouter.ai/api/v1/models)
- **企业工单处置。** Globant 12 月 9 日发布面向 SAP、JD Edwards 和 Salesforce 的托管服务，按解决的工单收费，专家监督 Agent。Zendesk 同期将自然语言流程编辑和端到端测试逐步交付给符合条件的新 Agent，按无需升级人工的自动解决量计量。两家公司都给出了可出售的服务和验收口径；公告未给出这些新增功能的签约金额。可验证的商机是为一类工单建立验收集并跟踪重开率、转人工率、每单总成本。[Globant](https://www.globant.com/news/globai-globants-ai-native-services-platform-launches-three-new-application-management-services) · [Zendesk 发布说明](https://support.zendesk.com/hc/en-us/articles/11617097098394-Announcing-natural-language-procedures-and-AI-agent-workspace-updates) · [计量规则](https://support.zendesk.com/hc/en-us/articles/6970583409690-About-AI-agents)
- **企业软件入口。** Google 于 12 月 9 日宣布分批开放 Workspace 中的 Gemini agent。Team Standard 有至多五席、30 天的试用；团队 minis 仍处于预览。适合已有多人在 Workspace 中交接资料的团队试一条真实流程。本机当前场景优先沿用现有工具。试用后的地区价格与续费条款须按账户核对。[Google Cloud 发布说明](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)
核查 UTC 2026-12-10T18:10:17Z。维护耗时约 2 分钟。

**12 月 11 日补充 · MiniMax M4。** 优先于 Ergo 试用的付费编码候选。Artificial Analysis 的 M4（Max）在 Terminal-Bench 4.1 为 56.1%，FrontierCode-AA 2.0 为 32.9%；Ergo 分别为 49.0%、28.8%。国内按量每百万未缓存输入／输出 token 为 5／20 元。5 万未缓存输入、1 万计费输出约 0.45 元。Go 连续包月 49 元，含 M4，受周额度限制，支持用订阅 Key 接入外部编码工具。若只用 M4，按上述任务估算，约 109 次/月达到相同按量账单，实际还取决于缓存、输出、用量分布及周额度。本机尚未付费实测，建议先用真实任务比较每个通过验收的交付成本。[M4 独立评测](https://artificialanalysis.ai/models/minimax-m4) · [Ergo 对照](https://artificialanalysis.ai/models/amazon-ergo/) · [国内 API 价格](https://platform.minimax.cn/docs/pricing/overview) · [订阅页](https://www.minimax.cn/m-plan) · [额度和工具](https://platform.minimax.cn/docs/m-plan/intro)
