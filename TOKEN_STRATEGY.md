# AI Token 消费升级路线与模型分工

**最近全面核查：2026-12-22（北京时间） · 下一轮全面查新：2027-03-22 起**

[原厂和网关详细比价](TOKEN_PLANS.md) · [真人组合方案](REFERENCE_PLANS.md) · [长期信源与真人体验](TOKEN_PLAN_SOURCES.md) · [中转站索引](RELAY_SOURCES.md) · [专业 Agent、Skill 与 Prompt](Agent与Skill调用清单.md)

以下以 ChatGPT Plus 主管、DeepSeek 分包的示例组合为起点，日常订阅及按量账单按个人实际情况计入。美元与人民币分别标价。所有新服务均是待账户验证的购买建议。根据实际瓶颈选择对应一条升级路径。

## 1. 总体消费档位

| 档位 | 主管 | 执行与分包 | 月度固定支出（不计现有 Gemini 实付、税费与按量 API） | 进入条件 |
| --- | --- | --- | --- | --- |
| A 起步 | ChatGPT Plus $20 | DeepSeek 直连、已有免费路线 | $20 | 日常工作、无连续额度压力 |
| B 轻量增加 | Plus | Vercel Token Pass $5 *或* 百度千帆 Mini 活动 ¥4.9（交互式 AI 工具） | $25 或 $20+¥4.9 | 有超过 $5 的同模型可替代用量，或想用一个月多模型补充 |
| C 稳定高频分包 | Plus | OpenCode Go $10，或腾讯云通用 Lite ¥39、MiniMax Go ¥49，根据任务选一个；必要时 Vercel Plus $20 | $30–40 或 $20+¥39–49 | 单个入门套餐持续触顶，模型质量与额度消耗已通过真实任务验证 |
| D 主管增量 | ChatGPT Pro 100 $100 | Vercel $5/$20 或 Go $10；按量补充低价模型 | $105–120 | Plus 新模型仍频繁触顶，连续耽误主业，补量成本或时间损失高于 $80 升级差价 |
| E 双主管/高价值复核 | Pro 100 $100 + Claude Pro $20 或 Claude Max $100 | 独立账户低价分包套餐或按量 | $120–200，加实际分包固定费 | 经常需要独立复核、复杂项目并行，或 Claude API 与 Claude Code 同时有真实需求 |
| F 高强度生产 | Pro 200 $200；必要时 Pro 500 $500 或 Claude Ultra $200 | Go Plus $40/Vercel Plus $20 或原厂企业 GPU/API 按用量 | 例 $240（Pro 200 + Go Plus）；双主管 $400 起 | 持续触顶且有计量明确的收入、交付或时间收益；优先按角色分别扩容 |

**起步建议**　轻量工作先维持 A。对照 B 的实际可替代用量，达到门槛再购一种月包。C 档优先评估 [Hermes + OpenCode Go $10 的常驻执行组合](REFERENCE_PLANS.md)。主管与分包按各自消耗升级，避免因廉价分包额度不足直接买高级主管套餐。

## 2. 主管 Token 的购买顺序

1. **ChatGPT Plus 内优先尝试 GPT-6.3 Astra（账户开放后）**。官方说明同一套餐在 Standard 速度下，相对 GPT-6.2 Astra 约有 3 倍包含用量。日常可用 Sol，重大设计、跨模块规划、科学与商业结论保留 Astra。12 月起 Plus 的高级 ChatGPT/Codex 用量逐步共享，先观察 Settings → Usage 的实际剩余额度。
2. **临时溢出**优先比较官方额外 Credits 与直接 API 的一个月预期账单。GPT-6.3 Astra 标准短上下文每百万新输入 $8、缓存输入 $0.40、输出 $40；保留相同工具能力的前提下，Sol 标准短上下文 $2/$10、缓存 $0.10。API 费用独立。用样例 50k 未缓存输入 + 10k 总计费输出计算，Astra $0.80，Sol $0.20。只算超出已有套餐的部分。
3. **连续触顶后升级 Pro 100**（每月多 $80）。若有持续不足，才升级 Pro 200（再加 $100）或 Pro 500（再加 $300）。当前三个 Pro 档均为共享周额度，无五小时限制；公开文档没有统一固定 token 总量，按实际账户百分比和真实项目消耗估算。Ultrafast 使用倍率较高，主要靠 Standard 速度完成长期任务。
4. **真正独立的高级主管**可试 Claude Pro（$20/月）完成高风险代码和专业写作复核，Claude 尚未在共享环境配置。Claude Max（$100/月）和 Ultra（$200/月）更值得在高消费阶段比较：Anthropic 公开说明 Max 为 Pro 的 5 倍周额度和 5h 额度，Ultra 每周 10 倍且验证账户无 5h 限制。符合条件并订阅满 7 日、绑定 Claude Console 组织后，Max/Ultra 分别可领取 $100/$200 的月度 API credit，用于 Claude API、Agent SDK 等。交互式 Claude Code 及其超额消费使用相应订阅或单独计费。若本来每月要用 $100 的 Claude API 且也需要交互式 Claude，这会是很有吸引力的组合。
5. **中转 API 作为公开低风险任务的临时额外主管候选**。先用官方短上下文价格建立基准，优先同一模型 ID、协议、推理等级。Codex CLI 的自定义模型通道需确认 Responses API、工具调用及状态续传；第三方模型内部工具与 ChatGPT 应用内的联网、文档、电脑控制等权益分别按实际支持能力核对。未验证的中转通道仅适合公开测试任务。

来源：[OpenAI 共享额度](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits) · [GPT-6.3 Astra 用量变化](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt) · [Pro 档位](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers) · [API 定价](https://developers.openai.com/api/docs/pricing) · [Claude 订阅档位](https://claude.com/changelog/ultra-plan) · [Claude API credit](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans)

## 3. DeepSeek 分包专用购买顺序

先按照用量预测选择一条。线上自动化脚本、项目后端、定时批任务须确认供应商允许通用 API，个人交互式 Token Plan 按其工具范围使用。

| 顺序 | 服务 | 费用、实际可用口径 | 选择条件 |
| --- | --- | --- | --- |
| 0 | **DeepSeek 直连 Flash 1214** | 谷 $0.15/$0.60 每百万新输入/输出，峰翻倍，缓存谷 $0.003。 | 小额、自动化、既有生产路由；优先用原有 ai-env.cmd cheap。 |
| 1 | **DeepRelay Base** | $0.99/月，DS 500M 输入/50M 输出，周 125M/12.5M，缓存输入全额扣、超额转按量。 | 公开任务低价测试候选。需核实际账单、来源和返回质量，详见原导读。 |
| 2 | **百度千帆 Mini** | 首购 ¥4.9/月页面显示 1,400 积分；12-17 官方公告 DS 1214 已接入，针对该版本闲时限时 5 折。首页通用 2 折文案适用于所列模型，1214 适用倍率需以具体抵扣明细再次核实。 | 国内交互式使用；先检查账号实际首购、续费、模型对应积分。不将活动下其他版本的折扣直接用于 1214。 |
| 3 | **Vercel Token Pass** | $5/月，最高 DS Flash 1214 $50 等值月额度、每5h 20%；GLM 5.3 $100，共享池。 | 支持通用 API，适合多电脑同一账户的公开任务；用专用 Key 严格限制套餐内花费。 |
| 4 | **腾讯云通用 Token Plan** | Lite ¥39/780 积分，Standard ¥99/1980，Pro ¥299/5980，Max ¥599/11980。第三方托管 DS 1214 促销谷价 6/24 积分每百万新输入/输出，峰价 12/48；恢复后谷 20/80。原厂直供的 deepseek/deepseek-flash 按 20/80（谷）计。 | 公开交互式开发任务需要国内支付、多模型；价格文档与模型列表中直供快照命名仍存在1017/1214差异，使用前确认实际 served model 与活动期。 |
| 5 | **OpenCode Go / Vercel Plus** | Go $10/月 DS 1214 单模型最高 $100 等值额度，5h 20% 周 50%；Vercel Plus $20/月，DS $100、GLM 5.3 $200，取消 5h 窗口。 | Go 对多模型更灵活；Vercel Plus 适合任务高度集中。 |
| 6 | **大量使用后独立比较原厂企业/API资源包** | 腾讯/百度/百炼等企业 API、正规网关、直连按量；按真实峰谷缓存、并发、任务合格率招标或采购。 | 达到 $50–100/月持续支出后，再比较企业资源包与批量折扣。 |

腾讯 Lite 对 DS 1214 的比较（50k 新输入+10k 输出）。促销谷时每任务 0.54 积分，780 月积分理论覆盖约 1,444 次；原价谷为 1.8 积分、约 433 次。真实并发、优惠截止和后台结算待核。使用原厂按量的对照基准按腾讯列出的人民币原厂谷时档为 ¥0.09/任务，约 434 个谷时任务达到 ¥39，峰时约 217 次。促销结束后全额用满才接近原价价值，缺少有效使用量便先按量。百度最新积分抵扣明细尚未取得，保留为价格候选。

来源：[DeepSeek](https://api-docs.deepseek.com/quick_start/pricing/) · [百度套餐](https://cloud.baidu.com/product/qianfan_home/token_plan_personal.html) · [百度 1214 接入公告](https://cloud.baidu.com/article/14063979) · [腾讯价格及模型](https://cloud.tencent.com/document/product/1823/130060) · [腾讯积分抵扣](https://cloud.tencent.com/document/product/1823/133811) · [Vercel](https://vercel.com/pricing) · [OpenCode Go](https://opencode.ai/console/go) · [DeepRelay](https://deeprelay.ai/pricing)

## 4. 少数重要模型的工作分配

下面为依据当前独立测试与官方资料作出的任务分配建议，只有已验证的本机通道才进入实际派工。候选先用公开样本或用户批准的真实任务验收。

| 模型 | 主要职责 | 建议推理档和质量检查 |
| --- | --- | --- |
| GPT-6.3 Astra | 主管、复杂项目规划、核心技术判断、最终审阅 | 中档起步，高风险升档。按完成的项目结果与用量衡量。 |
| GPT-6.2 Sol | 日常主管、一般代码修改和需工具的研究 | 中档起步；架构与关键证据冲突升级 Astra。 |
| Claude Opus 5.6 / Sonnet 5.6 | 高价值第二意见，独立代码审查、复杂文稿 | 需要独立复核时尝试 Sonnet，重大难题 Opus。12-21 发布，独立新版本同题效果待核；本机未配置。 |
| **DeepSeek V4.1 Flash 1214** | **默认分包、结构化提取、局部代码、测试、确定性边界分析** | 短任务默认关闭思考；复杂代码 high/max 按结果升级。独立评测 Max 的 Terminal-Bench 4.1 53.0%、FrontierCode-AA 2.0 28.4%，作者发布的 Claude Code 测试口径另有数据；本机旧模型名由官方自动路由到 1214。 |
| MiniMax M4 | 跨文件复杂代码、需要重复测试的修复、长上下文 | 与 DS 1214 同题做三次验收比较；Max 的相同两项为 56.1%/32.9%，但耗时更长；优先按量，M Plan Go ¥49/月在有足够实际用量后考虑。 |
| GLM 5.3 / 5.4 | 在 DS/M4 方案不确定时作规划和独立审查、视觉/文本 Agent；Go/Vercel/国内方案中共享预算 | 先用 GLM 5.3 的可负担配额测试具体工作，较困难且证据证实再升到 5.4。比较单位合格交付成本。 |
| Grok 4.7 | **公开 X 社交趋势、热点、营销素材与网站经营的观察候选** | 原生 X 信息与联网需求若有优势，优先先用现有免费/已付费 Grok 服务体验；API $2/$6 每百万新输入/输出，AA xhigh 综合 34，DS 1214 Max 38（12-22 页面）。普通批处理仍优先 DS/MiMo。The X Subscription Plus $8（月）、Premium $30 起含 Grok Bot，额度和 API 是不同口径。 |
| MiMo V2.6 Flash | 多模态输入、简单图像/语音信息提取和廉价日常工作 | 原厂价格新输入/输出 ¥1/¥2，先按量试，验收字段正确和原文定位。 |
| Tencent Hy4 Flash | 比 DS 更低成本的公开短文本筛选、标签、摘要和可程序化验收的分类 | AA $0.07/$0.28 每百万新输入/输出，综合 22、低任务成本；仅经真实抽样合格后用于相关任务。 |
| GPT-6 Luna | 低成本的 OpenAI API 备选，适合无需复杂推理的文本转换和简单结构化任务 | 原厂短上下文 $0.10/$0.50 每百万新输入/输出；优先用本地工具，只有具体任务需要模型并通过验收才增加该路线。 |

模型对照：[DeepSeek 1214 vs M4](https://artificialanalysis.ai/models/comparisons/deepseek-v4-1-flash-vs-minimax-m4) · [Grok 4.7](https://artificialanalysis.ai/models/grok-4-7) · [Hy4 Flash](https://artificialanalysis.ai/models/tencent-hy4-flash) · [MiMo 模型价](https://mimo.mi.com/models/zh-CN/mimo-v2.6-flash) · [OpenAI API](https://developers.openai.com/api/docs/pricing) · [X 订阅](https://docs.x.ai/x-subscription/pricing) · [OpenCode Go 模型分工经验](https://www.reddit.com/r/opencode/comments/1yq4be3/) · [DeepSeek 1214 GitHub 运行配置](https://github.com/vllm-project/vllm/blob/main/recipes/models/deepseek-ai/DeepSeek-V4.1-Flash.yaml) · [Princeton HAL](https://hal.cs.princeton.edu/) · [Claude Code 新模型变更](https://code.claude.com/docs/en/changelog)

## 5. 极低价 Codex、Claude 中转候选

供应商报价需结合每组的真实结算倍率、充值与续费门槛、输入/缓存/输出/思考口径。下表公开报价仅用于决定是否进入小样本核验，尚无对应购买、推理或验收记录。更多站点与比价工具见[中转逐站索引](RELAY_SOURCES.md)，含 Traxnode、8sToken 和 Oken。

| 方案 | 线索与价格（美元或人民币标明） | 选择判断 |
| --- | --- | --- |
| Modelflare | 其 12-14 文章列 GPT-6.3 Astra award $0.24/$1.20、stable $0.64/$3.20 每百万输入/输出；当前定价页展示一次充 $20 解锁 $0.12/$0.60 的分组。也有 Claude、Codex 兼容接口说明。 | 优先只看低门槛分组和账户支付条件，先核实际用量与工具支持。已有 $20 充值门槛不宜专门为测试解锁。 |
| ZNB.ai | relayAPI 作者记录 GPT-6.2 Astra ¥0.56/¥2.8、Opus 5.5 ¥0.6/¥3 每百万输入/输出。有第二个采集站列出更近通道信息但型号与时点不完全相同。 | 极低价发现候选；官方结账、数据政策、上游授权与实际质量均待核实。 |
| ToTokens | relayAPI 作者记录 GPT-6.2 Astra ¥0.88/¥4.4、Opus 5.5 ¥1.6/¥8 每百万输入/输出，称 ¥10 起充。 | 观察。该榜单多家购买链接经过作者站点，独立复核有必要。 |
| OpenRouter | 可直接查看型号、提供商、价格、路由及数据政策，通常为公开 API 市场报价。 | 通用多模型的价格验证基准和正规渠道候选。Codex 特性按具体接口核查。 |

来源：[Modelflare 自述价](https://modelflare.dev/articles/gpt-6-3-astra-demos-and-prompts) · [当前价格页](https://modelflare.dev/pricing) · [relayAPI](https://github.com/zzsting88/relayAPI) · [ZNB 报价第二来源](https://airecommended.github.io/sites/znbcodecom/) · [OpenRouter GPT-6.3 Astra](https://openrouter.ai/openai/gpt-6.3-astra)

筛选依据：指定模型版本、授权/上游说明、可查逐笔用量、稳定性、数据处理方式。先用无敏感内容的公开固定题、长上下文关键字召回、JSON/tool call、真实代码可运行测试及账单金额对比。重复用相同输入检查缓存计量。对比原厂同款和同档，输出模型名与简单自我介绍仅是线索。检测工具可参考 [veridrop 源码](https://github.com/canarybyte/veridrop)，任何第三方检测只传测试凭据、公开任务。涉及未公开专利、商业资料、账号或私有源码，使用批准的数据路径。

## 6. 将每周普查缩减为简易跟踪

周度优先读两个 GitHub 主源的更新记录（[wmpeng/codingplan](https://github.com/wmpeng/codingplan)、[mahonzhan/awesome-coding-plan](https://github.com/mahonzhan/awesome-coding-plan)）。辅以 [supercli 的每日快照](https://github.com/supercli-site/awesome-coding-plan) 和 [get-cheap-gpt](https://github.com/getcheap-dev/get-cheap-gpt)/[get-cheap-claude](https://github.com/getcheap-dev/get-cheap-claude) 中转线索。只复核能改变购买决策的差异，包括账号价格、续费、模型/上下文、额度与 API 条款、促销截止、重大模型能力升级。出现真实需求或独立评测冲突才做额外工作。无材料变化则短状态，停止本周检索。每隔三个自然月查新一次全目录；每周轻量检查首次完整研究 2026-12-22，下一轮大检索从 2027-03-22 起。详见 [高质量来源与检索词](TOKEN_PLAN_SOURCES.md)。
