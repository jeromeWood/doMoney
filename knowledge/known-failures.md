# 已知失败模式库

| ID | 症状摘要 | 根因模式 | 先查 | 典型修复 | 来源 Jira |
|----|----------|----------|------|----------|-----------|
| KF-001 | Grid 空、接口有数据 | 字段名驼峰/下划线不一致 | resultMap ↔ columns.field | 统一命名 |  |
| KF-002 | 条件查询无效 | 动态 SQL if 字段名写错 | XML if test | 修正 test |  |
| KF-003 | 仅某机构无数据 | 权限 SQL 过严或机构入参空 | 拦截器 + 权限 SQL | 补机构上下文 |  |
| KF-DEMO-001 | 机构用户 Grid 空、接口 200 total=0 | Kendo 传 organizationCode、Service 读 orgCode | parameterMap ↔ Service ↔ XML | 兼容双字段 + XML 非空 if | DEMO-JIRA-1042 |
