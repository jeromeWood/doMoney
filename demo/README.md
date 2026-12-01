# DEMO Walkthrough — DEMO-JIRA-1042

## 命令

```bash
python3 scripts/jira_repair.py triage --ticket demo/ticket/DEMO-JIRA-1042.md
python3 scripts/jira_repair.py trace --root demo/fixture/policy-query --url /api/policy/query
```

## 根因
Kendo 传 `organizationCode`，Service 只读 `orgCode` → SQL `org_code = null` → 0 行。

## 产出
- `demo/output/DEMO-JIRA-1042-triage-report.md`
- `demo/output/DEMO-JIRA-1042-task-summary.md`
