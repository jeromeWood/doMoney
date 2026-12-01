# DEMO-JIRA-1042
# 标题: 【保单查询】机构A用户打开保单查询列表为空
# 环境: test
# 模块: policy-query

## 描述
机构A业务员登录后进入「团体保单查询」，Kendo Grid 无数据，总数 0。
总公司账号同一条件可查到数据。
Network：POST /api/policy/query 返回 200，`{"code":0,"data":{"total":0,"rows":[]}}`。

## 复现步骤
1. 使用机构A账号登录
2. 打开 团体保单查询
3. 不输入条件直接查询

## 业务标识
policyNo 示例: G20260088
用户机构: ORG_A
