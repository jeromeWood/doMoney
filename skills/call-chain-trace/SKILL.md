---
name: call-chain-trace
description: >
  Trace a closed call loop from UI or API through Service and MyBatis to tables,
  then back to Kendo response fields.
---

# Call Chain Trace Skill

Produce:

```
Menu/Page → Kendo transport → Controller → Service → Mapper/XML → Tables
                 ↑_______________________________________________|
```

Stop after the smallest closed loop that explains the symptom.
