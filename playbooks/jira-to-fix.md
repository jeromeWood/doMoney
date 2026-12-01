# Playbook: Jira → Fix → Summary

面向：Maven 多模块团体保单（Kendo UI + Java + MyBatis）。

## 入口咒语

```text
按 jira-quick-repair 流程处理工单：
Jira: <KEY>
标题: <...>
描述: <...>
环境: <test/prod>
关键单号: <policyNo/endorseNo/...>
仓库路径: <path>
目标: 定位根因 → 最小修复 → 输出 Task Summary
```

## 阶段门禁

| 阶段 | Skill | 产出 |
|------|-------|------|
| A 分诊 | `jira-triage` | Triage Report |
| B 闭环 | `call-chain-trace` (+ `mybatis-kendo-trace`) | Call Loop |
| C 修复 | 工程实践 | 最小 diff |
| D 复盘 | `task-retro` | Task Summary |

禁止跳过 A/B 直接大改。
