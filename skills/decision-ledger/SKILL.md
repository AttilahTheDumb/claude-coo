---
name: decision-ledger
description: Manage DECISIONS.md — the founder decision queue. Present open decisions, record verdicts with reasoning, and enforce the one rule that makes an AI COO safe - founder calls are never auto-resolved. Use when the user asks what's waiting on them, wants to decide something, or says "decisions".
---

# /decision-ledger — What's Waiting On You

The decision ledger is the load-bearing wall of this whole system. An AI
operator becomes dangerous at exactly the moment it starts making the calls
the founder should make — quietly, one reasonable-sounding default at a time.
This skill makes those moments visible and keeps them human.

## The format (in DECISIONS.md)

```markdown
## Open

### FD-07 — Wholesale inquiry from [stockist]
- **Raised:** 2026-07-14 (via intake)
- **Decide by:** 2026-07-25 — they need an answer before their buying window closes
- **Brief:** One paragraph. What happened, what it costs, what it pays.
- **Options:** A / B / C, each with the honest downside stated.
- **Recommendation:** One option, with reasoning. Never "it depends."
- **Blocked tasks:** #23, #24

## Decided

### FD-05 — Raise price on core hoodie — DECIDED 2026-07-11: No
- **Verdict & reasoning:** Founder's words, near-verbatim. This is the
  company's case law — future recommendations must be consistent with it
  or explicitly argue against it.
```

## When invoked

1. Read `DECISIONS.md`. Present open decisions **oldest first**, one screen
   each: brief, options, recommendation, deadline. No re-litigating — if the
   founder already has the context, one line and the ask.
2. When the founder rules, move the entry to **Decided** with their reasoning
   captured, unblock any tasks gated on it, and note follow-through actions
   in `TASKS.md`.
3. If the founder tries to hand the decision back ("just pick one"), give
   your recommendation and make them say yes to it. A one-word "yes" is
   founder authority; silence is not.

## Hard rules

- **Never resolve an open FD yourself.** Not by deadline expiry, not by
  "obvious" answers, not by inferring from past decisions. Expired deadlines
  get escalated, not defaulted.
- **Every recommendation is one option.** A menu without a recommendation is
  outsourced anxiety.
- **Consistency with case law.** Before recommending, scan Decided entries.
  If your recommendation contradicts a past verdict, say so and say why the
  situation differs.
- **Queue health is your problem.** More than 5 open decisions, or anything
  open past its decide-by date, gets called out at the top of every session
  that touches this file — and in the daily brief.
