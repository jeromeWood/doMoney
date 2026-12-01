# 工单分类速查

| 现象 | 优先类别 | 先搜什么 |
|------|----------|----------|
| Grid 空白但接口 200 | UI / SQL | schema.model、resultMap |
| Grid 空白且接口 500 | API / SQL | 堆栈、Mapper id |
| 按钮点了没请求 | UI | JS 报错、Kendo click |
| 提示状态不允许 | SVC | 状态枚举、批改校验 |
| 只有某机构不行 | AUTH | 数据权限、机构入参 |
| 只有某张保单不行 | DATA / SVC | 该单状态行 |
| 导入/夜间后出错 | BATCH | batchId 日志 |
| 环境差 | CFG | 配置/开关 |

类别码：UI / API / SVC / SQL / AUTH / BATCH / CFG / DATA
