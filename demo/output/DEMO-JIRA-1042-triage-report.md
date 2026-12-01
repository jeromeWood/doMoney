# Triage Report

## Meta
- Jira：DEMO-JIRA-1042
- 标题：【保单查询】机构A用户打开保单查询列表为空
- 环境：test
- 类别主/次：AUTH（表象） / API（契约根因）

## 现象
机构A Grid 总数 0；总公司正常；接口 200 rows=[]。

## 入口线索
| 层 | 位置 | 备注 |
|----|------|------|
| JS | policyQuery.js | 传 organizationCode |
| Service | PolicyQueryService | 兼容 organizationCode/orgCode（已修） |
| Mapper | selectPolicies | orgCode 非空才过滤 |

## 根因假设（已证实）
organizationCode ≠ orgCode 字段契约断裂。
