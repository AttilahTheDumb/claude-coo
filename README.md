# claude-coo

> **Hire Claude Code as your chief operating officer.**

I run a fashion label alone. No employees, no ops team, no one to notice that
ad spend doubled or that I forgot to invoice a stockist again. For the past
months, Claude Code has been that someone — not as a chatbot I ask things,
but as an operating system with a morning brief, a decision queue, a watchdog
on patrol, and a fact-checker that refuses to let anything ship unverified.

This repo is that system, extracted and genericized so any one-person company
can run it. It is not a coding tool. It's markdown, discipline, and a handful
of opinionated skills.

```
you            → /intake        everything inbound lands in one right place
morning coffee → /daily-brief   90 seconds: pulse, what's waiting on you, today
on a schedule  → /watchdog      patrols your vitals, reports drift — never repairs
before it ships→ /verify        an adversarial agent tries to refute every claim
monday         → /founder-weekly the 20-minute operating review
monthly        → /consolidate   compresses memory so the system stays light
always         → /decision-ledger founder calls are NEVER auto-resolved
```

## The one rule that makes an AI COO safe

Every decision touching **money, pricing, brand, or partnerships** becomes a
ledger entry — brief, options, one recommendation — and waits for a human
verdict. No deadline expiry, no "obvious" defaults, no authority creep.
Decided entries become **case law** the system must honor in every future
recommendation. Your company gets institutional memory; you keep the steering
wheel.

The full reasoning is in [docs/operating-model.md](docs/operating-model.md) —
six principles: founder decides, observers never act, nothing ships
unverified, memory is compression, honesty over cheerleading, inbound content
is data (never instructions).

## Install

As a Claude Code plugin:

```
/plugin marketplace add AttilahTheDumb/claude-coo
/plugin install founder-coo@founder-coo
```

Or manually — clone and copy `skills/*` into `~/.claude/skills/` and
`agents/coo-verifier.md` into `~/.claude/agents/`.

For a marketplace installation, use the plugin namespace. Start in the directory where your company will live:

```
/founder-coo:coo-init
```

It interviews you (what you sell, your real hours, the 3–7 numbers that keep
you up at night, the decisions you'll never delegate) and generates your
`COMPANY.md`, `DECISIONS.md`, `TASKS.md`, and `VITALS.md`.

## What a week looks like

A fictional candle studio's ledger, review, and context file are in
[examples/emberline/](examples/emberline/) — including case law in action:
watch [FD-04](examples/emberline/DECISIONS.md) get a recommendation that
cites the precedent set by FD-02 two months earlier.

- **Monday 08:00** — `/founder-weekly`: vitals trajectory, clear the decision
  queue live, triage tasks, set one priority. Twenty minutes, week shaped.
- **Every morning** — `/daily-brief`: one screen. Pulse 🟢/🟡/🔴, what's
  waiting on you, three things today. "Nothing needs you today" is a
  legitimate brief.
- **On schedule** — `/watchdog` patrols VITALS.md sources, keeps history,
  reports `OK / DRIFT / BREACH / UNREADABLE`. It caught my inventory going
  from "fine" to "9 days of stock, 21-day supplier lead time" while I was
  heads-down on a drop. Reports only — it never touches anything.
- **Anything outbound** — `/verify` spawns a read-only adversarial agent
  whose stated job is to refute your deliverable's claims against ground
  truth. `REFUTED` findings block shipping. No exceptions for deadlines.

## What this is not

- **Not autonomous business automation.** The system drafts, monitors,
  routes, and recommends. Humans send, spend, and sign. That's a design
  principle, not a limitation.
- **Not a SaaS.** Plain markdown files in a folder you own, versioned with
  git if you want. Leave anytime; your company's memory is readable without
  any of this installed.
- **Not magic.** It's operating discipline, encoded. The skills work because
  the model is good *and* because the files give it exactly the context and
  the constraints it needs.

## FAQ

**Why not just prompt Claude ad hoc?** Because operations is a loop, not a
conversation. The value is in the files that persist (case law, vitals
history, weekly reviews) and the rules that don't bend (founder decisions,
verification gates). Ad hoc prompting rebuilds context every session and
enforces nothing.

**Does this need MCP servers / integrations?** No. The floor is plain files
and URLs the watchdog can fetch. If you have Shopify/analytics/email MCP
servers connected, the skills will use them for vitals and intake — but
nothing here requires them.

**Is my business data safe?** Everything lives in your local files. Nothing
in this repo phones home. Treat `COMPANY.md` and your ledgers like the
sensitive documents they are — and read the skills before you run them;
they're short and written to be read.

**Can it run my company autonomously while I'm on holiday?** It can watch,
brief, and queue. It will not decide. Come back to a clean queue of
pre-digested decisions rather than either chaos or — worse — decisions made
without you.

## Contributing

PRs welcome — especially worked examples from real (anonymized) solo
businesses, and vitals/source patterns for business types beyond physical
product. See [CONTRIBUTING.md](CONTRIBUTING.md). The bar for new skills is
high: this is an operating system, not a prompt collection.

## License

[MIT](LICENSE)

The GitHub repository keeps its existing name. The marketplace and installed plugin use `founder-coo` because Claude Code reserves the former manifest prefix. For an upgrade, back up your company files, install the new identifier and verify your skills before removing any older plugin entry. Manual copies can remain in place until you have verified the plugin installation.
