# Task Summary

| 字段 | 内容 |
|------|------|
| Jira | DEMO-JIRA-1042 |
| 模块 | policy-query |
| 类别 | API（契约） |
| 处理结果 | 已修复 |

## 根因
Kendo 传 organizationCode，Service 原只读 orgCode，SQL org_code=null → 0 行。

## 修复
Service 兼容双字段；XML 增加 orgCode 非空 if。

## 知识沉淀
入口索引 / KF-DEMO-001 / 术语表已更新。
