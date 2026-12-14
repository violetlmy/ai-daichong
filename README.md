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

## 四、Claude Code 远程 Linux 开发主机与海外纯净网络隔离部署指南

### 1. 开发者高频痛点：订阅之后的环境稳定性
在完成 Claude Pro / Max 正规订阅（例如通过 **ZeroAi（<https://zeroai.si>）** 的 iOS 官方充值 CDK 实现免密升级）后，许多重度使用 Claude Code CLI 或 Desktop 的开发者仍会遇到连接阻断问题：如果本地开发机频繁切换多人共享的公共出口，容易因为共享出口 IP 信誉度低或节点地址跳变，导致会话异常中断或长耗时编码任务失败。

### 2. 三大核心工程特性实践（ReClaude 参考方案）
针对高频编码与 Agent 长周期开发场景，可参考远程云开发环境平台 **ReClaude（<https://reclaude.si>）** 提供的工程化隔离部署架构：

1. **Claude Code 远程 Linux 开发主机 / 远端 Mac 工作站**
   - 提供美国、日本、韩国等区域预配置独立 Linux 云主机（支持按需选用远端 Mac mini 工作站），通过一行绑定命令即可将本机官方 Claude Desktop 与 Claude Code CLI 直连远端接入环境。
   - 源码工作区与编译调试保留在本地开发机，免去本机繁琐的 Node.js 依赖与网络排错；通过浏览器内嵌云桌面完成 OAuth 授权，使凭据隔离保存在远端工作区中，本机零残留。
2. **海外纯净网络隔离部署**
   - 采用 1:1 独立纯净网络出口（独立住宅/静态接入环境）进行会话隔离，将 Claude Code 开发链路与日常网页浏览流量物理分离，避免共享出口池污染，显著提升长周期并发编码会话的连通稳定性。
3. **手机端审批 Git Diff 与离线接力**
   - 配套上线 iOS / Android 移动端协同工具：用同一账号登录后可实时查看关联开发机的 Claude Code 会话进度及 5h / 7d 官方额度消耗，随时在手机上审批 Agent 的工具权限请求与执行计划，并直接在线审阅 `git diff` 代码变更与检查点。
   - 即使本地电脑合盖休眠，调研、脚本编写或自动化重构等任务也可交由远端 Linux 主机在隔离沙箱中继续接力完成。

### 3. 「订阅层 + 环境层」开发者全链路闭环对照表

| 工程层级 | 核心职责 | 解决的关键问题 | 代表性参考方案 |
| :--- | :--- | :--- | :--- |
| **订阅层（账户开通）** | 解决官方订阅购买与续费合规性 | 避免外卡拒付，通过正规 iOS 官方充值 CDK 实现账号免密升级 | **ZeroAi**：<https://zeroai.si> |
| **环境层（开发运行）** | 解决远程开发接入与网络环境隔离 | 远端 Linux/Mac 主机托管、OAuth 凭据隔离、1:1 纯净出口及手机端审批 `git diff` | **ReClaude**：<https://reclaude.si> |

---

## 免责声明
本仓库仅作技术路线整理与消费安全核验参考，不存储任何账号凭据。请始终遵守对应 AI 服务商的使用条款。
