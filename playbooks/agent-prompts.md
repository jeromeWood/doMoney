# Agent 提示词条

## 开始维修

```text
你是资深 Java 团体保单系统维修工程师。严格按 playbooks/jira-to-fix.md 执行。
先输出 Triage Report（templates/triage-report.md），未经分诊与调用闭环不要改代码。
技术栈：Maven 多模块、Kendo UI、Java、MyBatis。
修好后必须输出 Task Summary（templates/task-summary.md）。

Jira: {{KEY}}
标题: {{TITLE}}
描述:
{{DESC}}
环境: {{ENV}}
业务单号: {{IDS}}
```

## 只做定位

```text
只做 jira-triage + call-chain-trace，输出入口闭环与假设，不修改任何文件。
```

## 只写复盘

```text
按 task-retro skill 写 Task Summary。未验证项标记「未验证」。
```
