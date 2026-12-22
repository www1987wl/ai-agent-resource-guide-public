# AI Token 优惠与中转站的一手信源、发现路线

**专题核查：2026-12-22（北京时间）** · [直接购买导读](TOKEN_PLANS.md) · [预算升级顺序](TOKEN_STRATEGY.md) · [完整信源索引](TOKEN_PLAN_SOURCES.md) · [中转站索引](RELAY_SOURCES.md)

目标是尽早发现新供应商、模型线路、限时活动和真实使用体验，并保留能直接检查的原始价格、公告或评测记录。按「发布主体 → 直接采集/实际使用报告 → 推荐目录 → 二次转载」追溯，优先前两层。信源质量取决于其具体证据，站点收录数量和关注量仅反映覆盖。

## 最值得长期跟踪的入口

| 优先级 | 信源、入口 | 能提前拿到什么 | 核验方式与边界 |
| --- | --- | --- | --- |
| 最高 | [司南算力站点总表](https://compute.sinanlab.com/sites) · [每周榜](https://compute.sinanlab.com/rank) · [开放数据](https://compute.sinanlab.com/api-docs) · [变价 RSS](https://compute.sinanlab.com/feed.xml) | 12-22 站点显示 2,393 家目录，含首次收录、公开面板实际计价字段与可达性，按模型有价格变动 | 自报不接受被测方款项、不带返佣链接。其[方法](https://compute.sinanlab.com/method)、源站快照与修正记录可查；公开报价、连通探测、带 Key 的能力实测是不同证据。主要依赖源站公开字段，登录后独享价格可能缺失 |
| 高 | [禾维 AI / hvoyai/awesome-ai-api](https://github.com/hvoyai/awesome-ai-api) · [数据提供方](https://www.hvoyai.com/) · [GitHub 更新](https://github.com/hvoyai/awesome-ai-api/commits/main/) | 12-22 README 称收录 1,141 站，Traxnode、8sToken 均有专门条目；持续探测和公开报价、用户评价 | 目录由原采集者维护，阅读站点详情/更新时间、样本并回官网。部分条目仅有名称，没有价格或测试。12-22 GitHub API 55 Stars，覆盖价值高 |
| 高 | [API Ranking](https://apiranking.com/) · [Github 日更 100 站](https://github.com/apiranking/awesome-api-relay) | 300 余站的自述监测范围，具体线路真实付费测试、缓存、扣费和模型对照；其开源轮换榜明确列出 Traxnode | 站主可申请收录，站内有专属优惠及推荐，需区分利益关系与测试；轮换榜未列某站不表示未收录 |
| 高 | [Oken](https://www.oken.ai/zh) · [开发者发布原帖](https://www.nodeseek.com/post-1099537-1) · [测评与声明](https://www.oken.ai/zh/disclaimer) | 最初开发者由自身用量表格扩展为线路比价、稳定性和缓存检测，按模型找供应商 | 原帖为项目发布者自述，价格和实际调用由各供应商承担，具体数据及商业关系按站点再核。独立性为平台自身声明 |
| 高 | [NodeSeek](https://www.nodeseek.com/)（技术、推广）· [V2EX 推广区](https://www.v2ex.com/go/promotions) · [LINUX DO](https://linux.do/) | 站长发布、新站首发、价格调整、实际用户反馈，原始发布时间和评论链 | 以作者是否明确运营身份、官网互链、时间和真实账单为标准。例：[Oken 开发者帖](https://www.nodeseek.com/post-1099537-1)；[开发者自述新站上线](https://www.v2ex.com/t/1217605)；[用户实际体验](https://linux.do/t/topic/1071088/1)；部分社区限制公开内容或站名，按站规取公开信息 |
| 补充 | [DeeDee Pulse 提交入口](https://pulse.deedee.tech/submit) · [Claws-ZH/awesome-ai-api Issues](https://github.com/Claws-ZH/awesome-ai-api/issues) · [PR](https://github.com/Claws-ZH/awesome-ai-api/pulls) | 运营者投稿和社区申请收录通常先于目录更新。Pulse 声称次日进入探测流程，Claws-ZH 有运营者主动申请的 Issues 和可查看的探测数据 | 投稿为发布/自荐线索，收录或连通性不等于模型质量。不要提交账号、Key 或私人数据 |
| 补充 | [AiTest123](https://aitest123.com/) · [8sToken 官网公告抓取](https://aitest123.com/sites/8stoken-com) · [Veridrop 的公开检测目录](https://veridrop.app/relays) | 供应商公告快照及具体站点探测；Veridrop 的检测记录可按站查询 | 官网公告原文仍为商家自述，若测试来自用户需核样本与分组。Veridrop 另有认证展示，勿把展示位当作独立认证 |

## 实际反查验证：此前漏掉的三个节点

| 目标 | 最新追溯结果 | 最接近源头的可核实入口 |
| --- | --- | --- |
| Traxnode | 司南[专属档案](https://compute.sinanlab.com/s/traxnode.com)标注 2026-09-05 首次收录，来源 `directory:batch`，当前公开定价接口不可读。禾维 GitHub README 包含该站；API Ranking [轮换目录](https://github.com/apiranking/awesome-api-relay)亦明确列出。 | [Traxnode 官网](https://traxnode.com/) · [官方文档及计费](https://docs.traxnode.com/guide/models.html)。未找到可验证的运营者最初首发帖或司南批量名录的具体原始条目，不能把发现日期说成站点成立日。 |
| 8sToken | 司南[专属档案](https://compute.sinanlab.com/s/8stoken.com)标注 2026-09-02 首次收录，来源 `directory:aiapirank-hvoyai`。由[司南 9 月月报](https://compute.sinanlab.com/report/2026-09)回溯为 aiapirank 与 hvoyai 目录来源组合，禾维 README 也确实收录了同名条目。未能进一步确认最初是哪一条目录或哪个运营者帖子。 | [8sToken 官网与价格](https://8stoken.com/pricing) · [AiTest123 采集官网公告](https://aitest123.com/sites/8stoken-com) · [AI Relay Check 公开价格字段与快照](https://airelaycheck.com/providers/8stoken-com)。以站方公告核新模型、优惠和分组；不同域名/线路核主体，公开面板价格仍需结算验证。 |
| Oken | NodeSeek 上开发者本人发布[项目介绍](https://www.nodeseek.com/post-1099537-1)，介绍工具的产生原因、采集与测评范围。 | [Oken 官网](https://www.oken.ai/zh) · [缓存测评实验室](https://www.oken.ai/zh/evaluation-lab/cache_compare)；发布原帖及平台自己的数据是最直接入口。 |

司南 9 月报告还公开了其采集来源分布：公开名录批量、交叉来源、页面内容识别、aiapirank/hvoyai、GitHub 及站点互链。长尾站点集中在专门中转名录及运营者投稿渠道，泛搜 Coding Plan 或知名 GitHub 高星项目会漏掉这一批。下一轮应沿上述路径扩大覆盖。

## 低 Token 消耗的持续监测

1. **每周例行**先看司南 [changes.json](https://compute.sinanlab.com/changes.json) 或 RSS，以及当周[榜单](https://compute.sinanlab.com/rank)的变化；只提取关注模型、显著折扣、新站/重大故障数据。必要时由本地脚本读取[每日数据](https://compute.sinanlab.com/data_v2.json)中的 `new_sites`、`changes` 和目标模型字段，避免将全量 JSON 发给模型。数据生成时间和抓取快照须用于去重。GitHub 跟踪禾维最新提交和局部变化；已有订阅主源保持原安排。
2. 对可能改变采购结论的少数线索直接打开原厂/中转官网公告、价格、条款及发布者原帖；照需要核同一未缓存输入、输出、缓存、思考、倍率、充值比例和限额。遇上供应商没公开关键数据，标为待核，购买前再查实际账单。
3. **季度全面追踪**用目录的新增量与运营者投稿追溯开放源头，扫 NodeSeek、V2EX、Linux DO 原帖，补查厂商公开 `api/pricing`、`api/status`、官方 changelog；搜索词加“新站上线”“开业”“站长自荐”“申请收录”“换域名”“调价”“首充”“公告”“New API”“Sub2API”“relay launch”“provider directory”“submit provider”。只读取未经登录即可访问的公开信息。先检查覆盖，确认 Traxnode/8sToken/Oken 能否由通用源独立发现，以及是否出现有影响力的新站；优化检索源，避免每周扫描全部站点。
4. 记录首次发现来源、原始发布者、原始链接、日期、转述来源和实测范围。有提供实际原始采集或直接发布的替代信源时优先替换转述链接。已有独立测评和主流低价套餐按原有购买顺序推进；只在足够证据改变推荐时更新导读。
