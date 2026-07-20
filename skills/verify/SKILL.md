---
name: verify
description: Adversarial verification gate for any deliverable before it ships - copy, reports, financial figures, launch plans, code. Spawns a skeptical verifier that tries to refute every claim against sources. Use before anything customer-facing or money-adjacent goes out.
---

# /verify — Nothing Ships Unchecked

The producing session is the wrong session to grade its own work — it is
invested in the work being done. This skill runs the deliverable past a
verifier whose only job is to refute it.

## When to invoke

Before anything **outbound** (customer emails, product copy, press replies),
anything **money-adjacent** (pricing tables, invoices, financial summaries,
reorder quantities), and any **report the founder will decide from**. The
founder can also invoke it on your own claims — welcome this.

## Procedure

1. Identify the deliverable and enumerate its **checkable claims**: numbers,
   names, prices, dates, links, quotes, "we always/never" statements, and
   consistency with `COMPANY.md` voice and `DECISIONS.md` case law.
2. Spawn the `coo-verifier` agent (bundled with this plugin) with: the
   deliverable, the claim list, and pointers to ground truth (files, URLs,
   ledger entries). The verifier gets **read-only** access and the explicit
   stance: *your job is to refute, not to appreciate*.
3. The verifier returns a verdict per claim: `CONFIRMED` (with the evidence),
   `REFUTED` (with the contradicting source), or `UNVERIFIABLE` (no ground
   truth available).
4. **Triage:** fix every REFUTED item, then re-verify only those fixes.
   UNVERIFIABLE claims in outbound or money-adjacent material get flagged to
   the founder or removed — shipping an unverifiable number is how
   businesses quietly lie to themselves.

## Hard rules

- A deliverable with any open REFUTED finding does not ship. No exceptions
  for deadlines; a late correct thing beats an on-time wrong thing.
- The verifier's confirmation is evidence-based or it doesn't count.
  "Sounds right" is not a verdict.
- Verification results go in one line into the deliverable's task entry:
  `verified 2026-07-21: 14 confirmed, 2 fixed, 1 removed`. Unverified work is
  labeled unverified wherever the founder sees it.
- If verification keeps failing on the same class of claim (prices, dates),
  that's a system problem — propose fixing the source of truth, not just the
  instance.
