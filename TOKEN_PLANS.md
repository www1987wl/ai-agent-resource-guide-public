# Token Plan 选购导读

**核查日期 2026-12-22（北京时间）** · [检索节点和真人讨论索引](TOKEN_PLAN_SOURCES.md) · [真人方案](REFERENCE_PLANS.md) · [中转站索引](RELAY_SOURCES.md) · [Agent 调用清单](Agent与Skill调用清单.md)

**按主管与分包需求逐级扩容，并查看百度/腾讯优惠包、中转站线索及模型职责，请先读 [AI Token 消费升级路线与模型分工](TOKEN_STRATEGY.md)。**

## 直接推荐

| 情况 | 推荐决策 | 触发条件 |
| --- | --- | --- |
| 已有 Codex + DeepSeek 直连且用量较轻 | **继续使用已有方案，暂不新增付费订阅** | 先按实际 Flash 账单评估。可用免费候选做一两个公开任务的比较。 |
| 想在现有 Agent 中加一种高性价比包月 | **优先考察 Vercel Token Pass $5/月** | 多模型通用 API，尤其是 GLM 5.3 和 DS Flash；确认账户支付可用，预计能替代超过 $5/月的同等按量服务，或愿意为模型多样性额外付费。 |
| 国内 GUI/CLI、希望在新模型 M4 上做复杂代码 | **MiniMax 按量先试；用量够再考虑 M Plan Go ¥49/月** | 对三道有测试的实际任务比较首次验收和返工；若确实经常用 M4，再用实际周额度估算回本。 |
| 国内短期多模型试用 | **百炼 Token Plan Lite 新用户 ¥19.5** 或方舟 Agent Plan Small 限时 ¥9.9 起 | 仅限符合资格的公开/可提供内容的交互式 AI 工具任务。官方百炼优惠截至 2027-01-01 00:00（北京时间）；方舟需核订单的活动名额和续费价。两者择一，先用月付。 |
| 想低成本试 DeepSeek 第三方 | **dl.new 免费层先验证，DeepRelay $0.99 仅小额观察** | 公共、可复验任务。DeepRelay 额度溢出会按量扣费，社区有发帖奖励，先核账单和限额控制、质量、数据条款。 |
| 经常在不同模型间切换、需要更多廉价执行额度或常驻 Agent | **OpenCode Go $10/月，搭配 Hermes Agent 是优先试点方案** | 可替代用量足以覆盖 $10 月费，或者常驻编程工作流有独立收益。DS Flash 1214 主执行、GLM 5.3 备选、高级订阅审查。[组合分析](REFERENCE_PLANS.md) |

目前根据公开资料比价，各新套餐的中国地区注册、支付、实际推理质量、限额消耗及账号可用性仍待核验。所有推荐均为购买判断，实际订阅价格以结账页为准。

## 一、实际用量与回本

购买前从各设备的私人账单中汇总最近 30 天的新输入、缓存命中、推理及最终输出，按各模型峰谷价复算实际可替代金额。若已有 Flash 的可替代用量低于 $5/月，通常继续按量更省。新套餐的模型覆盖范围及额度窗口也应计入。

DeepSeek Flash 当前为 1214 版本；每百万未缓存输入、缓存输入和输出谷价分别是 $0.15、$0.003、$0.60，峰价翻倍。旧调用名 deepseek-v4-flash 仍有效。以假设任务累计 **50k 未缓存输入 + 10k 计费输出** 为统一账本（推理输出也纳入）。相同模型的同等调用可以比费用。不同模型还要看首次验收率、完成时间和返工。详见 [DeepSeek 官方价目与版本](https://api-docs.deepseek.com/quick_start/pricing/)。

| 每月标准任务数 | 原厂 Flash 谷价 | 原厂 Flash 峰价 | Vercel $5/月（额度充足时） | OpenCode Go $10/月（额度充足时） |
| ---: | ---: | ---: | ---: | ---: |
| 100 | $1.35 | $2.70 | $5 | $10 |
| 400 | $5.40 | $10.80 | $5 | $10 |
| 1,000 | $13.50 | $27.00 | $5 | $10 |

- Vercel 回本阈值约 **371 次/月纯谷价**或 **186 次/月纯峰价**；Go 约 741 次或 371 次。Vercel 在本文任务口径、$50 的 DS 标价额度下理论约 3,703 次/月；Go 在 $100 标价额度、无额外倍率时约 7,407 次/月。集中在高峰或少数窗口时须另外核算限额。模型混用、缓存、额外网络限制和付款手续费会改变结果。
- 月付订阅比较公式为「固定费用 + 超额费用 + 额外工具费用」。可用额度必须以同一计量公式折算，并同时满足 5h、周、月窗口，按额度用尽时的真实处理方式计算。
- 交付总成本 =（模型与工具费 + 分配/审核/返工时间 × 自定时间单价）÷ 合格交付数量。按月复看实际首次通过率。不同模型用同一真实任务和同样验收方式比较。
- 额外值得试的低价模型是 MiMo V2.6 Flash，原厂 ¥1/¥2 每百万未缓存输入/输出，示例任务 ¥0.07，¥39 的月费对应约 558 个同样任务的按量账单，包月白天可容纳约 585 次（见下）。若主要是短文本、图片语音输入，先按量核实任务表现。[MiMo 原厂定价](https://mimo.mi.com/platform/docs/zh-CN/price)

## 二、已核实的主要套餐（官方页面）

| 方案 | 当前价格、额度 | 可用场景与主要限制 | 判断 |
| --- | --- | --- | --- |
| **Vercel Token Pass** | $5 / 月，单用 GLM 5.3 的标价额度 $100；DS Flash $50；GLM 5.3 Flash、Kimi K3/K3.1 Pro 和 Ergo 各 $25；同一个池。每 5h 20% 月池；Plus $20 月、每模型额度翻倍且取消 5h 窗口。 | Hobby 可购买，无需 Pro 托管。支持 OpenAI 兼容 Gateway 接入，套餐路由采用 Wafer，官方 ZDR。专用 Token Pass key 到限额就停；普通 key 可回退付费。任何模型混用按比例扣池。 | **首选小额付费备用候选**；Plus 只有高密度使用时考虑。[12-18 官方公告](https://vercel.com/changelog/token-pass-now-starts-at-5-for-up-to-100-in-tokens) · [价目](https://vercel.com/pricing) · [路由](https://vercel.com/docs/ai-gateway/token-pass/models-and-routing) · [账单](https://vercel.com/docs/ai-gateway/token-pass/billing) |
| **OpenCode Go** | $10/月；Go Plus $40/月；年付 Go $108。DS Flash 1214 单模型 $100 / 月标价额度；不同模型额度有差异。5h 20%、周 50%，共享月池。 | 主要为编码 Agent 而设计，官方支持其他同类编码客户端；Use balance 可额外扣费。按模型查看峰谷倍率、隐私、Global 路由要求。 | 多模型备选，建议月付。[官方限额与 API](https://opencode.ai/docs/console/go/) · [模型额度表](https://opencode.ai/console/go) |
| **MiniMax M Plan Go** | ¥49/月；Explore ¥119，3 倍 Go；M4 和 DS V4.1 Flash 等使用周额度，官网未公开固定等效 Token 数。 | 官方 MiniMax Code 或订阅 Key 接入 Codex CLI、OpenCode 等。MiniMax Code 闲时半倍率为产品内权益，外部 Key 的具体规则按官方使用条款。 | M4 建议先按量。当前 API M4 ¥5/¥20 每百万输入/输出；示例任务 ¥0.45，约 109 次/月达到 ¥49。[订阅](https://www.minimax.cn/m-plan) · [官方应用价格](https://agent.minimax.cn/?open_pricing=1) · [用量规则](https://platform.minimax.cn/docs/m-plan/intro) · [按量](https://platform.minimax.cn/docs/pricing/overview) |
| **Fireworks Nexus** | Pro 起 $8/月，官方价格页说明开放模型包含在套餐与限额内；$40 等值额度见个人博客，待官方账户确认。 | Auto 路由开放模型与用户自己的闭源模型订阅或 API 凭据。闭源使用由相应渠道计量，具体独立付费条件看绑定模式。 | 已有 Codex 且频繁需要跨模型自动选择时再评估；当前手动路由足够。[原厂价格](https://fireworks.ai/pricing) · [路由文档](https://docs.fireworks.ai/nexus) |
| **Command Code** | Go $1/月+处理费；GOAT $10/月+处理费，最高 $100 模型用量，依模型有差异。Go 5h/周最多 $3/$6，GOAT 最多 $20/$50。 | Go 仅自家客户端和 CLI，第三方 API 须 GOAT 或按量 MOAT；额外余额可能继续扣费。 | Go 仅值得独立工具体验，GOAT 需与同价 OpenCode 比模型和输出效果。[定价](https://commandcode.ai/pricing) · [Go 边界](https://commandcode.ai/docs/plans/go) · [限额](https://commandcode.ai/docs/resources/usage-limits) |
| **Xiaomi MiMo Lite** | ¥39/月、41 亿 Credits；首购 88 折 ¥34.32，年付 ¥408；0:00–8:00 北京时间消耗系数 0.8。 | Flash 缓存/新输入/输出分别 2/100/200 Credits 每 token，Pro 2.5/300/600。示例任务 Flash 消耗 700 万 Credits，约 585 次；Pro 2,100 万，约 195 次。用于编程工具，官方禁止自动化脚本、自定义后端等。 | 有集中多模态需求时再试。按量价格与其 Credits 口径本接近，满额和夜折影响收益。[套餐](https://mimo.mi.com/docs/zh-CN/price/token-plan) · [个人版使用条款](https://mimo.mi.com/platform/docs/zh-CN/price/tokenplan/subscription) |
| **阿里云百炼 Token Plan Lite** | 正价 ¥39/月、20,000 Credits，新用户 ¥19.5；Essential ¥79，优惠 ¥39.5；Standard ¥139、Pro ¥312。限时优惠到 2027-01-01 00:00 北京时间。 | DeepSeek 1214、千问等多模型。部分 DeepSeek 模型空闲 5 折；仅指定 AI 工具交互，个人版输入和输出用于模型优化；额度与模型抵扣系数结合。旧 Coding Plan 是不同产品。 | 符合条件、可使用公开数据且需要短期多模型试用时考虑 Lite。先确认续费及活动价。[官方订阅条款](https://help.aliyun.com/zh/model-studio/token-plan-personal-overview) · [使用规范](https://help.aliyun.com/zh/model-studio/token-plan-permissions-and-usage) · [抵扣规则](https://help.aliyun.com/zh/model-studio/token-plan-usage-quota) |
| **火山方舟 Agent Plan Small** | ¥40/月目录价；页面显示新用户限时 ¥9.9 起、最多两个月折扣，实际资格和续费价核订单。每月/周/5h 分别 20,000/7,000/2,000 AFP。 | 指定工具含 Codex CLI、OpenCode、Hermes；各模型使用等级和抵扣系数不同，文本和向量权益限制直接 API；超额后付费可选。 | 国内短期候选，先对照实际套餐模型与 AFP；不建议仅因首购价长期订阅。[活动页](https://www.volcengine.com/activity/agentplan/) · [官方规格](https://docs.volcengine.com/docs/ark/agent-plan-personal-plan-overview?lang=en) |
| **DeepRelay Base** | $0.99/月，500M 输入/50M 输出，周 125M/12.5M。缓存输入按全额 token 扣量。不同模型倍率：DS Flash 为基准，GLM 5.3/5.4 ×12，Kimi K3.1 Pro ×30。按量 DS Flash 1214 谷 $0.06/$0.0012/$0.24 每百万新输入/缓存/输出，峰翻倍。 | 同一 API 连续调用，超过周/月或套餐模型范围会按量结算。供应商独立交付质量待验证；公开社区有发帖奖励，不能把推广当独立验证。 | **小额观察候选**，先核超额控制、隐私和返回版本/任务验收。避免长约。[原厂定价与 FAQ](https://deeprelay.ai/pricing) · [利益披露的 Reddit 比价帖](https://www.reddit.com/r/DeepSeek/comments/1y33162/) |
| **dl.new** | Free 10M / 周、Lite $3/月 25M / 周，均按 95.5% 缓存、3.8% 新输入、0.7% 输出假设展示。Starter 首月 $3.50，续 $7。 | 缓存 token 计作 0.02，有效每周计数分别约 0.641M、1.6025M；以 60k 完全未缓存任务约 10、26 个/周。免费层无需卡，支持第三方 Key；实际额度随缓存而变。 | **低成本试用首选**，需验证免费注册条件和模型响应。低缓存短任务包月可能很快耗尽。[定价与计算](https://dl.new/pricing) · [条款](https://dl.new/terms) |
| **DSSUB Starter** | $9.90/月自动续费；单次月付 $19.80，年 $89。5h 40M points、7 日 240M points，输入（含缓存）×1，输出（含推理）×100。 | 标准示例含 1M 输出积分 + 50k 输入积分，约 1.05M points/任务，约 38 次/5h、228 次/周。 | 对高输出的 agent 成本优势受限，本机观察。[套餐官方明细](https://dssub.com/subscription/) |

## 三、质量与真人经验

2026-12-22 在 Artificial Analysis 同一发布对比页面，M4 Max 和 DS Flash 1214 Max 分别为 Terminal-Bench 4.1 **56.1% / 53.0%**，FrontierCode-AA 2.0 **32.9% / 28.4%**。综合指标 43 / 38。该页不同推理档的数据表明，M4 的优势伴随更长任务耗时；测试服务商、模型版本、思考预算都影响结论。Agent 同题验收记录仍需要补充。[独立同口径比较](https://artificialanalysis.ai/models/comparisons/deepseek-v4-1-flash-vs-minimax-m4)

- Linux DO 12-20 Vercel 实测有一个公开任务、客户端统计及后台截图，作者反馈适合轻量用量；评论对峰谷和吞吐有分歧。结合 Vercel 官方价表和套餐计量再判断。[讨论原帖](https://linux.do/t/topic/3394006)
- V2EX 12 月中旬关于国内高性价比套餐的讨论出现了多模型分工意见及 OpenCode 缓存用量记录。记录的 token 大半来自缓存，理解配额时需要扣除这部分的低价影响。[原帖](https://origin.v2ex.com/t/1263511)
- Jia Wei Ng 年末综述值得快速浏览，整理了 Vercel、Nexus、Go 与 Command Code 的取舍，注意文章内估计值和最新官方条款的差异。[个人博客](https://jiaweing.com/blog/best-ai-coding-plans-year-end-2026)
- DeepRelay 相关 Reddit 帖有明确领取推广信用额的披露。它的计量说明值得按官方数据复算，真实体验和长期可靠性仍待验证。[披露帖](https://www.reddit.com/r/DeepSeek/comments/1y33162/) · [社区讨论](https://www.reddit.com/r/opencode/comments/1xtynsz/)

## 四、剩余供应商

[供应商与信息节点索引](TOKEN_PLAN_SOURCES.md)保留 BytePlus、Z.ai、Kimi、百度千帆等官方入口与社区线索。[中转站索引](RELAY_SOURCES.md)集中列出 Traxnode、8sToken、Oken 等新增来源和逐站核对入口。知乎讨论公开访问遇登录限制，已根据读者提供的子木Bin 答案内容查阅公开官方资料，并形成[带条件的 Hermes + OpenCode Go 参考方案](REFERENCE_PLANS.md)。

每周滚动核对最新方案、模型 ID、订阅价、首购/续费差异、过期优惠、使用边界和真实配额。将变动依据更新到本导读和节点索引。保留历史价格判断以便对照；有效期内没有适合的优惠时继续现有用量方案。
