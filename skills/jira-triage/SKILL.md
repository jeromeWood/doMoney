---
name: jira-triage
description: >
  Triage a Jira ticket for a Maven multi-module group-insurance Java system
  (Kendo UI frontend + MyBatis backend). Classify symptom, extract search keys,
  pick entry points, and produce a fix plan before editing code.
---

# Jira Triage Skill

## Hard rules
- Prefer minimal, evidence-based fixes.
- Always produce Triage Report before code changes (`templates/triage-report.md`).
- After fix, produce Task Summary (`templates/task-summary.md`).

## Categories
UI / API / SVC / SQL / AUTH / BATCH / CFG / DATA

## Algorithm
1. Extract search keys (error, menu, URL, policyNo, …)
2. Locate frontend entry (menu → JS → transport.url)
3. Locate backend entry (Controller → Service → Mapper/XML)
4. Form 1–3 falsifiable hypotheses
5. Fill Triage Report, then fix
