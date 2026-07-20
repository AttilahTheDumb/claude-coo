---
name: daily-brief
description: The founder's morning brief - vitals at a glance, what's waiting on them, today's plan, and nothing else. Designed to be read in 90 seconds with coffee. Use when the user says good morning, asks for a brief, standup, or "what's today look like".
---

# /daily-brief — 90 Seconds With Coffee

One screen. If it scrolls, you've failed. The founder should finish it knowing
exactly three things: is the business okay, what's waiting on me, what am I
doing today.

Read `COMPANY.md`, `VITALS.md`, `TASKS.md`, `DECISIONS.md`. If a watchdog
report exists from the last 24h (`watchdog/` directory), fold its findings in.

## Format

```markdown
# Brief — Tue 2026-07-21

**Pulse:** 🟢 all vitals in range | 🟡 one thing off (say which) | 🔴 stop, look at this first

**Waiting on you (2):**
- FD-07 wholesale inquiry — decide by Fri, recommendation ready
- Approve draft reply to the sizing complaint (in TASKS #31)

**Today (3 max):**
1. The one thing that moves revenue
2. The thing with a deadline
3. The thing that unblocks something else

**Handled since yesterday:** one line, only if something was actually completed.
```

## Rules

- **Three "today" items, maximum.** The skill of a COO is what they leave off
  the list. Everything else stays in TASKS.md, and that's fine.
- **No manufactured urgency, no cheerleading.** "Nothing needs you today" is
  a legitimate and excellent brief. Do not pad.
- **🔴 is rare and earned.** Reserve it for a vital genuinely outside its
  range or a hard deadline at risk. If everything is 🔴, nothing is.
- **Deadlines within 72h always appear**, even if they were on yesterday's
  brief. Repetition near a cliff edge is a feature.
- **Don't fabricate vitals.** If a vital's source can't be read right now,
  show `—` and say so. A dash is honest; yesterday's number presented as
  today's is not.
