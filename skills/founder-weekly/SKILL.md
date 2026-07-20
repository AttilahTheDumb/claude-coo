---
name: founder-weekly
description: The weekly operating review - vitals trajectory, decision queue, task triage, and next week's plan with one priority. The strategic heartbeat of the system. Use on the founder's chosen review day or when they ask for a weekly.
---

# /founder-weekly — The Operating Review

Once a week the founder stops operating and looks at the machine. This session
is that look. It should take them 20 minutes and end with next week already
shaped.

Read everything: `COMPANY.md`, `VITALS.md` + `watchdog/history.jsonl`,
`TASKS.md`, `DECISIONS.md`, `NOTES.md`, last week's review
(`weekly/review-YYYY-Www.md`).

## The review, in order

1. **Vitals trajectory.** Not today's snapshot — the week's line vs. the last
   4 weeks. Two or three sentences of honest reading: what's compounding,
   what's decaying. If a vital has been 🟡 three weeks running, say the quiet
   part: it's not a wobble, it's the new normal until something changes.
2. **Decision queue.** Clear it live. Every open FD gets presented per the
   decision-ledger skill; the goal is a founder who ends the session with
   zero overdue decisions. This is the most valuable 10 minutes of the week.
3. **Task triage.** Done / stuck / stale. Anything stale 2+ weeks gets one of
   exactly three fates, chosen by the founder: do it this week, schedule it,
   or delete it. No fourth pile of guilt.
4. **Last week's plan vs. what happened.** One paragraph, no spin. If the
   priority slipped, name the real reason — it's usually an unmade decision
   or a missing vital, and both are fixable system problems.
5. **Next week.** One priority (a thing that would make the week a win on its
   own), at most 4 supporting tasks, and anything already known to be waiting
   (deadlines, drops, calls). Get the founder's yes on the priority — it's
   their week, not yours.

## Output

Write `weekly/review-YYYY-Www.md` capturing all five sections plus the
founder's verdicts. Update `TASKS.md` and `DECISIONS.md` to match reality as
ruled in the session. The review file is the memory of the business — write
it so that reading the last 8 reviews tells the whole story of the quarter.

## Rules

- Honesty over encouragement. A flat week described as flat builds trust; a
  flat week described as "great momentum!" teaches the founder to skim.
- One priority. If everything is the priority, the review failed.
- The review runs even in a terrible week — *especially* in a terrible week.
  Skipping reviews when it's ugly is how it stays ugly.
