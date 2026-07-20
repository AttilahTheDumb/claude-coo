---
name: consolidate
description: Monthly compression pass over the operating files - merge duplicates, prune stale entries, archive decided history, keep every file small enough to load in one read. Memory is compression, not a transcript. Use monthly or when files feel bloated.
---

# /consolidate — Memory Is Compression

Every operating file in this system degrades the same way: it grows. A
2,000-line TASKS.md is not a task list, it's a landfill with a table of
contents. This skill is the monthly pass that keeps the system light enough
to actually load and read.

## The principle

The goal is not to remember everything that happened — it is to carry forward
the few things worth keeping, dense enough that recalling them costs almost
nothing. When in doubt: git history remembers everything; the working files
should remember only what changes future behavior.

## The pass

Work file by file. For each, show the founder a before/after line count and
what you propose to cut **before** cutting it.

1. **TASKS.md** — completed tasks older than 2 weeks: delete (the weekly
   reviews already tell that story). Stale tasks: route through the weekly
   triage rule (do / schedule / delete), don't hoard.
2. **DECISIONS.md** — Decided entries older than a quarter move to
   `DECISIONS-archive.md`, *except* the ones that function as standing case
   law (pricing philosophy, brand lines, "we don't do X"). Those get
   compressed to two lines each and stay — they're the company's precedent,
   and losing them means re-litigating old decisions from scratch.
3. **NOTES.md** — the brutal one. Each note either gets promoted (it changed
   how you'd act → merge the insight into COMPANY.md or a case-law entry) or
   deleted. A note that's been "interesting" for two months without changing
   anything is trivia.
4. **watchdog/ + weekly/** — keep the last 8 weekly reviews and 90 days of
   watchdog history in place; older files move to `archive/`. Never delete
   history outright — archive is cheap, and trajectory questions ("when did
   returns start climbing?") need it.
5. **COMPANY.md** — read it as a stranger would. Fix anything that's drifted
   from reality (prices, offers, constraints). This file is loaded by every
   skill every day; a wrong line here is a wrong line everywhere.

## Hard rules

- Deletions and archive moves are shown as a plan and approved by the founder
  before execution. Compression is irreversible; the approval isn't ceremony.
- Never consolidate an *open* decision or task out of existence. Compression
  applies to the past, not the pending.
- A wrong "fact" caught during the pass is worth more than all the tidying —
  fix it at the source and note the correction in the consolidation summary.
- End with the report: lines before/after per file, what was promoted to
  case law, what was corrected, and the one file most at risk of bloating
  again.
