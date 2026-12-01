# 技术检查清单：Kendo + Java + MyBatis

## 前端 Kendo
- [ ] 定位具体 `*.js`
- [ ] transport URL / type
- [ ] parameterMap 是否改名
- [ ] columns.field 与 JSON 一致
- [ ] Network payload / 响应摘要

## Controller
- [ ] method + path 匹配
- [ ] 入参注解与统一返回包装

## Service
- [ ] 状态机校验文案
- [ ] 事务边界 / 吞异常

## MyBatis
- [ ] Mapper 方法 ↔ XML id
- [ ] `<if>` 分支是否裁掉关键条件
- [ ] resultMap / camelCase

## 权限
- [ ] 拦截器 / 数据范围 SQL / 后端强校验
