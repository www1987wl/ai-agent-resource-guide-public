# Codex、Claude 与低价 API 中转站索引

**核查日期 2026-12-22（北京时间）** · [购买档位](TOKEN_STRATEGY.md) · [原厂套餐](TOKEN_PLANS.md) · [信源总表](TOKEN_PLAN_SOURCES.md) · **[近源信息与新站发现](SOURCE_ORIGINS.md)**

优先用官网确认真实价格和客户端条款，再按站点、具体分组、模型版本查独立实测。下列均为公开资料候选，尚无本库付费验收结果。币种、充值换算和日期不同的报价不可直接并排当作同一服务。推荐顺序依实际可用性和质量证据更新。

## 推荐手动查看的中转信息源

| 节点 | 用途 | 判断 |
| --- | --- | --- |
| [司南算力总表](https://compute.sinanlab.com/sites) · [变价 RSS](https://compute.sinanlab.com/feed.xml) · [禾维 AI](https://github.com/hvoyai/awesome-ai-api) | 两个实际覆盖 Traxnode、8sToken 的直接采集目录，司南可核首次收录和采集路径 | **中转长尾发现首选**，先查原始报价、最近采集和探测性质；详见[来源反查](SOURCE_ORIGINS.md) |
| [API Ranking](https://apiranking.com/) · [GitHub 日更](https://github.com/apiranking/awesome-api-relay) | 线路价格、实际扣费和测试；日更表含 Traxnode | 补充主要模型/分组，注意推广与专属优惠标记 |
| [Oken 中文站](https://www.oken.ai/zh) · [缓存测评实验室](https://www.oken.ai/zh/evaluation-lab/cache_compare) | 模型、线路、报价、延迟、消耗、上下文完整性；站方自报监控 289 模型和 4,987 条线路 | **首选按模型搜索中文中转的补充入口**。数据来自站方，注意商业关系；测评需自行使用隔离的测试凭据，避免提交常用 Key |
| [relayAPI](https://github.com/zzsting88/relayAPI) | 6,037 Stars（12-22 API 快照），作者定期实测、分组价格与月报 | **首选 GitHub 跟踪**。部分链接经作者网站，核独立证据 |
| [get-cheap-gpt](https://github.com/getcheap-dev/get-cheap-gpt) · [get-cheap-claude](https://github.com/getcheap-dev/get-cheap-claude) | 定时检测模型站点，发现新增渠道 | 周度按增量查；核样本、模型与费用 |
| [AI 中转站导航](https://airecommended.github.io/) · [APIRanking](https://apiranking.github.io/relay-prices/) · [AiTest123](https://aitest123.com/) · [AI API Price](https://aiapiprice.com/) | 站点档案、价格及短期通道探测 | 对比站点域名与具体分组，注意采集偏差和快照日期。部分实测页此次只能通过搜索摘要获取 |
| [OpenRouter](https://openrouter.ai/models) · [Artificial Analysis](https://artificialanalysis.ai/) | 公开 API 市场及模型综合评测 | 价格和模型性能参照点。不同服务商同名模型可有差异 |

## 逐站检索入口及当前判断

| 节点 | 官方入口、独立线索 | 12-22 记录及建议 |
| --- | --- | --- |
| **Traxnode** | [官网](https://traxnode.com/) · [计费文档](https://docs.traxnode.com/guide/models.html) · [司南档案](https://compute.sinanlab.com/s/traxnode.com) · [AiTest123 历史测试](https://aitest123.com/sites/traxnode-com) | 官方历史文档列 Codex 分组 ×0.35、Claude max_free ×1.25（Claude Code 专用限制），并要求查实时模型广场。司南 9-05 已收录，当前公开价格不可读，现行新型号价格、充值换算与授权说明待核。**纳入低价 Codex/Claude 观察**，先核实时模型和同组账单。 |
| **8sToken** | [官网](https://8stoken.com/) · [官方价格](https://8stoken.com/pricing) · [司南档案](https://compute.sinanlab.com/s/8stoken.com) · [官网公告快照](https://aitest123.com/sites/8stoken-com) · [公开报价采集](https://airelaycheck.com/providers/8stoken-com) | 司南 9-02 已从 aiapirank/hvoyai 目录链收录，列出公开价格字段与充值换算，尚无该档案的付费一致性/能力实测。具体模型、分组、域名主体和真实结算待核。**观察，待验证后再考虑充值。** |
| **Oken** | [官网](https://www.oken.ai/zh) · [模型线路示例](https://www.oken.ai/zh/model-detail?id=2) | 主要价值在聚合发现、比价和测评。若使用其购买或路由功能，另查订单主体、实际供应商与余额规则。当前不计为已验证模型执行渠道。 |
| Modelflare | [定价](https://modelflare.dev/pricing) · [价格说明](https://modelflare.dev/articles/gpt-6-3-astra-demos-and-prompts) | GPT-6.3 Astra 低价组、自称稳定组与充值门槛；详细价格见[消费路线第 5 节](TOKEN_STRATEGY.md)。优先低门槛小额验证。 |
| ZNB.ai | [relayAPI](https://github.com/zzsting88/relayAPI) · [第三方报价](https://airecommended.github.io/sites/znbcodecom/) | GPT/Opus 极低价线索，官方订单与授权待核；观察。 |
| ToTokens | [relayAPI](https://github.com/zzsting88/relayAPI) | 提供 GPT/Opus 低价样本和起充线索；实际入口、模型、结算及上游待核。 |
| DeepRelay | [定价](https://deeprelay.ai/pricing) | $0.99 DeepSeek 包月，溢出费用及发帖激励需核；见[详细比价](TOKEN_PLANS.md)。 |
| dl.new | [定价](https://dl.new/pricing) | 免费层和小月包，额度按高缓存假设展示；先用免费层。 |
| DSSUB | [订阅](https://dssub.com/subscription/) | DeepSeek 专项积分，高输出消耗限制，观察。 |

其余原厂、网关及便宜套餐集中在[供应商总表](TOKEN_PLAN_SOURCES.md#长期供应商节点)。同一站点有多域名、镜像、不同组或注册入口时，优先确认官方相互链接与订单主体，再登记新的报价。避免因最低显示价格、用户自报模型名或单次成功就提升为常用执行路线。用公开合成任务检查实际模型工具调用、上下文、首次验收、延迟与真实计费。涉及机密数据时须使用已批准的通道。
