# 团体保单术语表

| 术语 | 英文/代码常见写法 | 含义 | 相关表/字段（示例） | 备注 |
|------|-------------------|------|---------------------|------|
| 团体保单 | group policy / grpPolicy | 以投保单位为主体的保单 | `t_grp_policy` |  |
| 投保单位 | holder / company | 企业客户 |  |  |
| 被保人 | insured / member | 名册中的个人 |  |  |
| 批改/保全 | endorse / preserve | 承保后变更 |  |  |
| 机构 | org / branch | 管理机构维度 |  | 常关联数据权限 |
| 机构编码（前端） | organizationCode | Kendo 上下文常用名 |  | 可能与后端不一致 |
| 机构编码（后端） | orgCode | Service/MyBatis 常用名 | org_code | DEMO-JIRA-1042 |
| 保单号 | policyNo | 业务主键之一 |  | 日志必打 |
| 批单号 | endorseNo | 批改单主键 |  |  |
