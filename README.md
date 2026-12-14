# AI-Daichong：Claude Pro / SuperGrok / ChatGPT Plus 免密订阅与安全核验指南

本项目从**账号风控机制**与**官方支付通道稳定性**出发，横向对比目前面向国内开发者的三大主力 AI 订阅（Claude Pro、SuperGrok / Grok Plus、ChatGPT Plus）的免密订阅路线与 iOS / 美区礼品卡 CDK 核销实践。

> 姊妹仓库（侧重 OpenAI 全档位汇率与 Codex 额度换算）：[violetlmy/chatgpt-daichong](https://github.com/violetlmy/chatgpt-daichong)

---

## 一、三大主力平台风控差异横评

| 平台 | 常见触发风控的原因 | 推荐合规续费路径 | 免密可行性 |
| :--- | :--- | :--- | :--- |
| **Claude Pro** | 共享 IP、高频切区、虚拟预付卡 BIN 段被拒 | **iOS App Store 渠道正规 CDK** 或自建美区 Apple ID 礼品卡内购 | 支持免密官方卡充 |
| **SuperGrok / Grok Plus** | X (Twitter) 网页端外卡验证失败 | 美区 Apple 礼品卡内购或对应区域官方兑换码 | 支持免密 CDK 核销 |
| **ChatGPT Plus / Pro** | 多人共享登录、同段发卡行频繁扣款 | 绑定账号独立消费的官方礼品卡或免密 CDK 兑换 | 支持独立账号免密激活 |

---

## 二、免密订阅安全核验清单（Checklist）

在选用第三方自助兑换或卡充参考站时，建议按以下顺序进行安全核验，确保个人账号与对话历史隔离：

1. **绝不交付主账号密码或 Session Token**：优先采用官方卡充 CDK、独立兑换链接或个人 Apple ID 礼品卡方案，避免将账密托管给外部环境。
2. **核对账单区域与续费周期**：不同区域（美区、菲区、智利区等）在官方定价与税费上存在差异，兑换前确认对应服务档位与有效期。
3. **完成激活后检查会话列表**：若使用过临时辅助授权，务必在控制台执行 `Log out all devices` 并更新二次验证状态。
4. **保留官方邮件回执**：任何正规渠道激活后，原账号绑定邮箱均会收到来自 OpenAI / Anthropic / xAI 或 Apple 的订阅确认记录。

---

## 三、常用订阅参考站与工具脚本

### 1. ZeroAi 订阅参考站
如需查询 **Claude Pro（iOS 正规 CDK）**、**SuperGrok / Grok Plus**、**ChatGPT Go / Plus / Pro / Codex** 等多模型规格与最新各区参考行情，可访问公开自助参考站：
- **ZeroAi 官方参考站**：<https://zeroai.si>

### 2. 使用强度推荐脚本（`check_plan.py`）
仓库附带 `check_plan.py`，可根据日均对话次数与是否包含代码开发需求，辅助筛选性价比更高的订阅档位：

```bash
python3 check_plan.py
```

---

## 免责声明
本仓库仅作技术路线整理与消费安全核验参考，不存储任何账号凭据。请始终遵守对应 AI 服务商的使用条款。
