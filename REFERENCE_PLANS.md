# 有实际工作流的真人参考方案

**审核日期 2026-12-22（北京时间）** · [按预算购买](TOKEN_STRATEGY.md) · [套餐比价](TOKEN_PLANS.md) · [信源索引](TOKEN_PLAN_SOURCES.md)

## 首选常驻执行组合：Hermes Agent + OpenCode Go + 已有高级主管

**建议级别：优先试点（需要连续编码、定时研究或长期运行的工作流，且订阅实际回本时购买 $10 月包）。**

灵感来自知乎作者子木Bin 的[组合方案原文](https://www.zhihu.com/question/2057034509728605415/answer/2116385220589101175)。公开访问遇登录限制，本次根据读者提供的回答正文评估，并回溯以下官方文档。保留原作者署名和链接，以下为独立改编及判断。

### 实际额外得到多少可用额度？

| 组成 | 实际权益 |
| --- | --- |
| Hermes Agent | 免费开源执行器，负责调用多个已配置模型和常驻工作流，其自身不会发放推理 Token。|
| OpenCode Go | **支付 $10/月**，若整月只用 DS Flash 1214，有 $100 的该模型标价等值额度；只用 GLM 5.3 有 $200。二者共享耗用比例，例如各用完各自单模型上限的一半就耗完一池。5h 和周窗口也限制速度。它是折扣订阅权益，不能兑现或转让。|
| WorkBuddy/CodeBuddy Free | **可获得额外免费积分**。官方列个人免费版每月 100 基础积分，新客 250 积分（14 天有效），限时活动每个有效活跃日另给 30。假设 30 天均满足活动条件、活动持续，合计每月基础与活动最多约 1,000 积分（首月注册奖励另计，实际可用受有效期和消耗限制）。Pro 每日 50 积分，但需额外订阅。|
| 已有 ChatGPT 等订阅 | 在允许的客户端和接入方式中消耗原有权益，新增 Hermes 入口无须视为新增一份 ChatGPT 额度。|

原作者的关键想法是将便宜的 Go 执行额度、Buddy 免费补充权益和已有高级订阅放进适合的工作流。Buddy 积分无法直接换算成固定 Token 数量，因每个模型、任务和上下文的积分消耗不同。多区账户叠加与第三方插件消耗积分尚未获得官方授权证据，不计入推荐预算。参考[Buddy 正式价格](https://www.codebuddy.ai/docs/zh/ide/Account/pricing)、[活动政策](https://www.codebuddy.ai/docs/workbuddy/Subscription)和[Hermes 官方 Go 接入](https://opencode.ai/docs/console/harnesses/hermes/)。

| 模块 | 审核后的选择 | 证据和使用条件 |
| --- | --- | --- |
| 常驻执行器 | Hermes Agent，自托管 Linux 主机适合常驻；先用已有合适运行环境验证 | [NousResearch 源码](https://github.com/NousResearch/hermes-agent) GitHub API 12-22 显示约 275k Stars，近期有提交；[provider 注册表](https://github.com/NousResearch/hermes-agent/blob/main/hermes_cli/providers.py) 含 OpenCode Go 与 OpenAI Codex。运维与工具权限按任务配置。 |
| 廉价执行 | OpenCode Go $10/月，DeepSeek V4.1 Flash 1214 主力，GLM 5.3 备选 | [Go 官方文档](https://opencode.ai/docs/console/go/) 明确将 Hermes 0.21.6+ 列为已验证客户端，支持会话标头；[额度](https://opencode.ai/console/go) 单用 DS 为 $100 标价等值/月、GLM 5.3 为 $200。5h 消耗最多 20%，每周最多 50%，模型共享一池。属于编码 Agent 订阅，非编码后台任务的使用范围依官方条款/授权。 |
| 免费补充 | 在官方 WorkBuddy 或 CodeBuddy 客户端完成有实际需求的短问答或低风险审查 | [官方订阅政策](https://www.codebuddy.ai/docs/workbuddy/Subscription) 和[积分](https://www.codebuddy.ai/docs/ide/Account/credits) 显示限时每日活动 Free 30 分、Pro 50 分，须有有效客户端任务，次日自动发奖。单纯登录/打开不满足条件；每人和账户每日最多一份。积分消耗受模型、上下文和任务影响。 |
| 高级主管和验收 | 已有 ChatGPT/Codex 或其他经过授权的高级订阅负责设计、复杂疑难题与高价值审查 | Hermes 源码支持 `openai-codex` provider，仍需以实际账号、登录方式和订阅允许范围验证。按任务明确验收，编译/测试等确定性检查优先，避免每次输出都再次调用高级模型。 |

## 为什么采纳、哪些细节仍待确认

- **采纳角色分工。** 廉价 DeepSeek 承担实现和修复，GLM 或已有高级模型补充方案与独立审查。固定额度促进分包成本可控，Hermes 负责统一工作流和常驻任务；持续任务量足够时有望产生净收益。
- **Go 的回本条件。** 按[统一成本示例](TOKEN_PLANS.md#一实际用量与回本)，对 50k 新输入和 10k 输出的 DS Flash 标准任务，$10 月费约相当于原厂纯谷价 741 次或峰价 371 次。标价额度需结合实际能替代的账单、5h/周窗口、工作区价格折算、缓存和模型混用计算。轻量用量可先直接 API 或 $5 Vercel。Go 60% 折扣线索可在[官方模型价表](https://opencode.ai/console/models)核对；启用 DeepSeek 1214 需检查 Global 隐私区域设置。
- **Buddy 优惠的可持续性。** 限时活动不能算进稳定每月保证额度。官方条款限制利用脚本、插件、API 或批量注册等方式不当获取奖励，且每人每日最多一次。双区账号叠加奖励的合法资格、账户积分互通范围、外部 Hermes 插件的授权、具体 DS 或 Kimi 模型扣分均未确认。先用官方客户端和真实活动，未确认前预算按零免费外部配额计算。参考[英文活动条款](https://www.codebuddy.ai/docs/workbuddy/Subscription)和[中文订阅政策](https://www.codebuddy.ai/docs/zh/ide/Account/Subscription)。
- **支付条件。** 中国区注册、微信/支付宝是否可用依实际账号结账。税费与账单地址按真实资格及所在地申报。独立主机、外部订阅登陆及插件维护还会带来时间和运行成本。

## 推荐的试点流程

1. 先比较现有客户端对本来就要做的三个公开或已批准的任务的投入、首次通过率、重试和审查时间。如果明确需要常驻执行，再试 Hermes 的官方 Go 接入，先用一月预算验证。
2. 选择 DS Flash 1214 执行，保留 GLM 5.3 为不同能力候选。关闭不需要的可扣费回退，检查每次显示的模型、实际剩余额度和工具验收结果。
3. 高级模型只审计划、验收失败或高影响结论；记录一次合格交付的总成本。按任务实际访问范围审计常驻 Agent 权限，避免将秘密或私有资料发送到未批准的通道。
4. 观察 5h、周和月配额，核对一个完整账单周期后再决定续订、升档或替代。如果尚未回本，轻量工作沿用现有按量或[更便宜的方案](TOKEN_PLANS.md)。

## 其它值得读的原生方案

| 原始材料 | 推荐用途 |
| --- | --- |
| [Jia Wei Ng 的 2026 年末方案总结](https://jiaweing.com/blog/best-ai-coding-plans-year-end-2026) | 国内外多种包月与不同消费等级取舍；逐项回溯官方期限和最新费率 |
| [Linux DO 付费 Coding/Token Plan 简览](https://linux.do/t/topic/2102919) | 查中文厂商和各样式订阅；评论里的历史价复核 |
| [OpenCode Go 模型分工经验](https://www.reddit.com/r/opencode/comments/1yq4be3/) | 模型选择、窗口和实际额度优化的社区参考 |
| [Linux DO Vercel $5 实测](https://linux.do/t/topic/3394006) | 比较低预算多模型补充方案，单一用户案例 |

原帖、公开资料、官方支持和实测结论应分别标记。每周只检查能改变购买决定的方案变动，季度全面检索新的组合。
