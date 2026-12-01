---
name: mybatis-kendo-trace
description: >
  Specialized tracing between Kendo UI dataSource contracts and MyBatis XML
  for Java group-policy systems.
---

# MyBatis ↔ Kendo Trace Skill

## Common failures
1. parameterMap rename mismatch
2. Dynamic SQL silent skip
3. resultMap typo
4. Date/BigDecimal parse blank
5. Pager contract mismatch

Diff request JSON → DTO → Mapper binds → SQL → resultMap → Grid fields.
