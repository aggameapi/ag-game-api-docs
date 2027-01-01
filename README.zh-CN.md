# AG GAME Slots API 接入指南

**官方网站：** [https://aggameapi.com/](https://aggameapi.com/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--home) · [GitHub 官方账号](https://github.com/aggameapi)

**[浏览 1,459 款游戏](https://aggameapi.com/zh-cn/game-catalog/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--game-catalog)** · [查看 13 家厂商](https://aggameapi.com/zh-cn/providers/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--providers) · [PG Soft](https://aggameapi.com/zh-cn/providers/pgsoft/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--pgsoft) · [Pragmatic](https://aggameapi.com/zh-cn/providers/pragmatic/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--pragmatic)

> **10 Years. 1 API. 1,400+ Games. More Control.**
>
> Flexible API solutions built for slot platforms worldwide.

**十年打磨，致力于为全球Slot平台提供更高效、灵活的API解决方案。**

AG GAME 面向 iGaming 平台提供 B2B 游戏聚合服务。平台可通过一套 Slots API 查询 13 家厂商的游戏、创建游戏会话，并按现有账务系统选择[单一钱包（Single Wallet，也称 Seamless Wallet）或转账钱包](https://aggameapi.com/zh-cn/insights/wallet-models-for-slots-api/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--wallet-models-for-slots-api)。

[2026-12-15 游戏目录](docs/game-catalog.md)收录 **1,459 条记录**。[地区清单](docs/global-coverage.md)列出 **165 个地区与币种组合**，覆盖 **159 种币种代码**。具体游戏版本、钱包模式、适用市场与商户开通情况在接入时逐项确认。

- **评估接入范围** [浏览游戏目录](https://aggameapi.com/zh-cn/game-catalog/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--game-catalog-2)，再按[接入流程](https://aggameapi.com/zh-cn/integration-process/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--integration-process)准备首批上线清单。
- **验证钱包回调** [运行本地示例](examples/README.md)，用 PHP、Node.js、Java 或 Python 查询厂商，再用 Postman 重放结算回调，确认余额只变动一次。
- **安排免费联调** [确认测试范围与生产开通条件](docs/faq.zh-CN.md#free-testing)，再与项目团队核对测试权限和调用限制。
- **查找答案** [中文常见问题](docs/faq.zh-CN.md) · [V5.0.0 技术参考](https://aggameapi.com/zh-cn/api-docs/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--api-docs) · [English guide](README.md)

> 公开指南基线：AG GAME Slots API V5.0.0
>
> 最后复核：2026-12-28

<a name="关于-ag"></a>

## 关于 AG GAME

AG GAME 的 Slots API 让平台通过相同的接口管理不同厂商的游戏、钱包与交易记录。项目团队可以逐项确认首批内容、钱包模式、RTP 配置及地区要求。

当前业务能力包括：

- **1 套 API，1,400+ 款 Slot 游戏：**通过统一接入组织经项目确认的游戏内容，减少逐一维护不同技术路径的工作；
- **RTP 灵活可调：**针对适用的游戏与版本，按项目方案和目标市场要求提供项目级 RTP 配置能力；
- **两种钱包模式：**根据平台架构支持单一钱包和转账钱包两种接入方向；
- **支持全球 165 个地区与币种组合：**围绕已公布的覆盖清单提供项目评估与 API 接入支持；
- **全球低延迟访问：**通过全球分布式访问架构缩短区域访问链路，支持跨地区稳定使用；
- **更高运营控制力：**把游戏会话、钱包事件、交易记录、记录核对和项目配置纳入一条交付流程。

项目启动阶段会结合游戏版本、部署区域和网络条件，确认游戏范围、RTP 配置、访问节点、语言、币种及多地区交付方案。

完整介绍见 [AG GAME 公司介绍](docs/about-ag.zh-CN.md)、[业务介绍](docs/business-overview.md)和[全球 165 个地区与币种组合](docs/global-coverage.md)。

## 业务能力概览

| 方向 | AG GAME 提供什么 | 为平台带来的价值 |
| --- | --- | --- |
| 内容聚合 | 一套 API 接入经确认的 1,400+ 款 Slot 游戏 | 减少重复内容接入工作 |
| 平台集成 | 游戏目录、会话启动、钱包、商户与记录流程 | 用一套集成模型连接核心技术路径 |
| 运营配置 | 在适用游戏和项目范围内提供 RTP 灵活配置 | 为获准项目团队提供更清晰的运营参数控制 |
| 钱包架构 | 单一钱包与转账钱包方向 | 适配平台现有余额与账本模型 |
| 全球服务 | 支持 165 个地区与币种组合，并采用全球低延迟访问设计 | 为多地区项目缩短访问路径并准备落地范围 |
| 技术交付 | 范围确认、联调准备、测试、核对与上线支持 | 把 API 接入转化为可验收的实际项目 |

## 一套 API 接入 13 家游戏厂商

AG GAME Slots API 当前整合以下 13 家游戏厂商：

**PGSoft · Pragmatic · Evoplay · 3 Oaks Gaming · JILI · CQ9 · CP Games · WG Games · TADA · JDB · FC · BG · HSD**

厂商发现、游戏列表和游戏会话启动通过一套接入流程完成。查看[游戏厂商目录](docs/game-providers.md)、完整的[1,459 条游戏名称映射](docs/game-catalog.md)或结构化的[游戏目录 JSON](data/game-catalog.json)。

## Slots API 接入通常覆盖什么

Slots API 接入把游戏启动、内容和运营连接成一条完整协作路径：

- 获取双方确认的游戏厂商、分类和内容；
- 创建玩家游戏会话并处理返回路径；
- 选择并实现单一钱包或转账钱包；
- 确保资金类请求在重试时只产生一次业务结果；
- 查询游戏和钱包记录，用于支持与核对；
- 验证超时、重试、回调和交易状态不确定等场景。

实际可用内容、币种、语言、市场、凭据和环境配置均属于项目级确认范围。

## 适合哪些团队

- 评估接入与交付范围的平台或产品负责人；
- 将 API 映射到现有玩家、会话和钱包架构的技术负责人；
- 准备记录查询、差异核对和问题处理的运营团队；
- 负责测试用例、责任分工、验收和上线准备的项目团队。

## 当前公开 API 范围

当前 V5.0.0 公开范围包含四组共 17 个 endpoint：

| 范围 | 主要用途 | 公开数量 |
| --- | --- | ---: |
| 游戏目录与会话 | 获取内容、创建游戏会话、结束玩家会话 | 5 |
| 单一钱包回调 | 协作处理余额、玩家、投注、结算和取消 | 5 |
| 转账钱包 | 转入、转出、余额、交易查询和资金恢复 | 5 |
| 记录与商户 | 查询游戏记录和商户配置 | 2 |

英文 [Public API surface](docs/api-surface.md) 列出了各 endpoint 能力和集成用途；官网还公开签名方法、代表性字段和脱敏示例，供技术评估。资金回收与商户配置两项高敏感能力的精确路径保留在受控实施资料，并与真实 Base URL、凭据、完整字段约束、最终回调清单和生产配置一并提供；公开内容不等于完整生产协议。

## 从集成方案开始

1. 确认首批内容、币种、语言和目标市场范围。
2. 梳理现有玩家身份、会话、钱包和账本责任。
3. 根据现有架构选择钱包模式。
4. 约定请求唯一性、重试、超时和核对规则。
5. 在测试环境验证最短的游戏启动和钱包路径。
6. 在生产批准前覆盖失败和恢复场景。

## 内容导航

- [AG GAME 公司介绍](docs/about-ag.zh-CN.md)
- [AG GAME Company Profile](docs/about-ag.md)
- [业务与解决方案](docs/business-overview.md)
- [全球 165 个地区与币种组合](docs/global-coverage.md)
- [13 家游戏厂商](docs/game-providers.md)
- [完整游戏目录映射](docs/game-catalog.md)
- [公开 API 范围](docs/api-surface.md)
- [单一钱包与转账钱包](docs/wallet-models.md)
- [典型接入流程](docs/integration-workflow.md)
- [本地测试结果（英文）](docs/local-test-results.md)，核对四次请求中的错误返回与重复结算。
- [钱包回调验收表（英文）](docs/wallet-callback-acceptance.md)，标明联调责任和验收依据。
- [可靠性与记录核对](docs/reliability-and-reconciliation.md)
- [接入准备与验收清单](docs/integration-checklist.md)
- [中文常见问题](docs/faq.zh-CN.md) · [English FAQ](docs/faq.md)

公司介绍和常见问题提供中英文版本，其余技术专题以英文为主。

## 安全实践

API 密钥、商户代码、Secret、白名单、生产主机、回调主机、玩家数据和真实交易记录应在指定的私有技术渠道中管理；签名密钥只能保存在受控服务端环境，不得进入浏览器代码、客户端包、日志、工单、聊天或公开 Issue。公开示例统一使用占位值。

生产接入前，应在最终项目协议中确认并测试时间戳与 nonce 防重放、商户级授权、频率与交易限制、幂等、未知结果核对和日志脱敏。本公开指南不表示服务端已经启用这些控制。

提交可能的泄露问题前请阅读 [安全说明](SECURITY.md)。

## 官方入口

- [AG GAME 中文官网](https://aggameapi.com/zh-cn/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--zh-cn)
- [中文 AG GAME Slots API 文档](https://aggameapi.com/zh-cn/api-docs/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--api-docs-2)
- [中文 Slots API 概览](https://aggameapi.com/zh-cn/slots-api/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--slots-api)
- [支持国家与地区](https://aggameapi.com/zh-cn/supported-countries/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=readme-zh-cn--supported-countries)
- [English guide](README.md)

项目启动阶段，AG GAME 与平台团队会把所需厂商、游戏、币种、语言、钱包模式和目标地区整理为确认后的交付方案与技术测试范围。
