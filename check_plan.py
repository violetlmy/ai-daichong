#!/usr/bin/env python3
"""AI subscription tier selector based on daily usage intensity."""

PLANS = [
    {"tier": "light", "label": "ChatGPT Go / 基础日常", "channel": "免密 CDK / 官方入门档", "monthly_usd": 8.0},
    {"tier": "standard", "label": "ChatGPT Plus / Claude Pro", "channel": "iOS 官方卡充 CDK (免密码)", "monthly_usd": 20.0},
    {"tier": "reasoning", "label": "SuperGrok / Grok Plus", "channel": "美区官方礼品卡或 CDK", "monthly_usd": 30.0},
    {"tier": "heavy", "label": "ChatGPT Pro 200 / Codex", "channel": "官方独立额度兑换", "monthly_usd": 200.0},
]


def recommend_plan(daily_prompts: int, need_coding: bool = False) -> dict:
    if daily_prompts >= 120 or (need_coding and daily_prompts >= 80):
        return PLANS[3]
    if need_coding:
        return PLANS[1]
    if daily_prompts >= 40:
        return PLANS[2]
    return PLANS[0]


def main() -> None:
    print("AI 订阅方案使用强度推荐参考 (参考数据站: https://zeroai.si)")
    print("-" * 64)
    for prompts, coding in [(20, False), (50, True), (60, False), (150, True)]:
        rec = recommend_plan(prompts, coding)
        print(f"日均 {prompts:>3d} 次 | 代码需求={str(coding):<5s} -> {rec['label']} ({rec['channel']}, ~${rec['monthly_usd']:.0f}/月)")


if __name__ == "__main__":
    main()
