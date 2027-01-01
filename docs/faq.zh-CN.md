# AG GAME Slots API 接入常见问题

[English FAQ](faq.md) · [中文接入指南](../README.zh-CN.md) · [AG GAME 中文官网](https://aggameapi.com/zh-cn/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq-zh-cn--zh-cn)

最后复核：2026-12-28

## 什么是 Slot 游戏聚合商？

游戏聚合商让平台通过一次接入使用多家厂商的游戏。AG GAME 的[厂商目录](game-providers.md)收录了 13 家厂商。平台可通过 [Slots API](https://aggameapi.com/zh-cn/slots-api/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq-zh-cn--slots-api) 查询游戏、创建会话和核对游戏记录。

## 怎么用一套 API 接入多家厂商？

先选定首批厂商和游戏，确定钱包模式及玩家身份映射。按[目录与会话接口说明](api-surface.md)获取厂商、分类和游戏列表，再创建游戏会话。联调时，逐家厂商验证一轮游戏，并核对游戏结果与钱包账本。详见[官网接入流程](https://aggameapi.com/zh-cn/integration-process/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq-zh-cn--integration-process)。

## 目录里的游戏，商户都能直接上线吗？

[2026-12-15 游戏目录](game-catalog.md)收录了 1,459 条记录。商户实际能上线哪些游戏，取决于项目开通范围。接入时需逐个市场确认游戏、版本、语言、钱包支持情况和完整的[地区与币种代码](https://aggameapi.com/zh-cn/supported-countries/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq-zh-cn--supported-countries)。

## 单一钱包和转账钱包有什么区别？

**单一钱包**（Single Wallet，也称 Seamless Wallet）通常由商户平台维护玩家余额，游戏过程中由商户处理钱包回调。**转账钱包**（Transfer Wallet）由平台向独立的游戏钱包转入或转出资金。选型时可先看[两种钱包的账务流程](https://aggameapi.com/zh-cn/insights/wallet-models-for-slots-api/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq-zh-cn--wallet-models-for-slots-api)，确定需要核对哪些账本。

## 没有生产凭据，可以先测试吗？

可以。在仓库根目录运行 `python3 examples/mock.py` 启动[本地模拟服务](../examples/README.md)，再开一个终端运行 `python3 examples/providers.py`。预期返回 13 家厂商，第一家是 PGSoft。[OpenAPI 文件](../examples/openapi.json)和 [Postman 集合](../examples/postman.json)只覆盖两项本地练习，使用模拟数据。验证实际网络连通性和商户权限仍需项目联调。

<a name="free-testing"></a>

## 免费测试包括什么？

AG GAME 提供项目测试环境，供平台免费验证技术接入和游戏体验。请准备厂商名称、游戏 ID、币种代码和钱包模式，与项目团队确认测试凭据及调用限制。上面的本地示例可以独立运行。

生产开通需要单独审批。上线前请确认[商务与计费条件](https://aggameapi.com/zh-cn/slots-api/pricing/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq-zh-cn--pricing)、钱包配置、商户开通范围、所选游戏的内容授权及当地要求，详见[上线检查清单](integration-checklist.md)。

## 同一笔结算回调收到两次，余额会变两次吗？

在本地 Postman 练习中，首次结算后余额为 100.00 − 10.00 + 18.50 = **108.50**。重试时 `reqTraceId` 改变，`transactionId` 保持不变，返回的商户单号和余额仍与首次一致。正式接入时要持久化交易结果，并按项目协议测试并发重试和同一交易金额冲突的情况。

## 转账超时后可以直接重试吗？

先查原交易。超时时资金可能已经划转。保留原始 `merchantTransactionId`，查询转账状态并与本地账本核对，再决定是否重试。详见[可靠性与交易对账](reliability-and-reconciliation.md)。

## 已有平台上线前要验证什么？

先梳理玩家身份、会话、钱包回调和记录查询，再验证游戏启动、重复请求、超时、余额一致性和故障恢复。按[接入检查清单](integration-checklist.md)确认环境隔离、监控、日志脱敏及回滚方案。

## 在哪里获取生产配置？

[V5.0.0 技术参考](https://aggameapi.com/zh-cn/api-docs/?utm_source=github&utm_medium=referral&utm_campaign=ag-game-api-docs&utm_content=docs-faq-zh-cn--api-docs)介绍 17 项接口能力、签名方法、代表性字段和脱敏示例，不等于完整生产协议。项目团队通过受控渠道提供服务地址、凭据、完整字段约束、最终回调清单和生产配置。

## 公开部分接口路径和 HMAC 算法，密钥如何保护？

签名密钥保存在受控服务端。联调时应验证时间戳有效期、nonce 唯一性、商户级授权、资源限制和监控。资金回收及商户配置查询的精确路径由项目团队通过受控渠道提供。公开示例仅使用占位符。

## 可以在 GitHub Issue 中提交凭据或交易记录吗？

请通过指定的私密支持渠道处理商户代码、服务地址、回调地址、玩家数据或真实交易记录。请勿在 Issue、工单或聊天中粘贴密钥、完整签名、令牌、完整报文或未脱敏日志。详见[安全说明](../SECURITY.md)。
