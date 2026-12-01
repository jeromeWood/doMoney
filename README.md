# Jira Quick Repair Kit

面向 **Maven 多模块团体保单系统**（前端 JSP/Java + **Kendo UI**，后端 **Java + MyBatis**）的 **Jira 快速维修**工具包。

目标路径：**分诊 → 调用闭环 → 最小修复 → Task 总结 → 知识回写**

## 包内容

| 路径 | 作用 |
|------|------|
| `skills/` | Agent Skill：分诊 / 闭环追踪 / MyBatis↔Kendo / 复盘 |
| `playbooks/` | 阶段门禁流程与提示词 |
| `templates/` | Triage Report、Task Summary、回归清单 |
| `checklists/` | Kendo+Java+MyBatis 核对表 |
| `knowledge/` | 术语表、入口索引、已知失败模式 |
| `scripts/` | `triage_hints.py` / `jira_repair.py` |
| `demo/` | 内置工单 + 迷你缺陷工程 + 已填报告 |
| `.cursor/skills/` | Skill 符号链接 |

## 快速开始

```bash
python3 scripts/jira_repair.py triage --ticket demo/ticket/DEMO-JIRA-1042.md
python3 scripts/jira_repair.py trace --root demo/fixture/policy-query --url /api/policy/query
```

详见 `demo/README.md`、`playbooks/jira-to-fix.md`。
