---
name: grill-me
description: "Interrogate the user's request before acting: investigate first, expose assumptions, and settle load-bearing decisions before any task that changes files, runs commands with effects, or performs multi-step work. Also use when the user asks to grill, challenge, clarify, or stress-test a question or plan. Skip reading, explanations, status checks, one-line lookups, and decisions already settled in the conversation."
---

# Grill me

Adapted from Matt Pocock's `grilling` procedure (MIT; see `LICENSE` and the README credits for the other sources). If the client's question tool, its limits or its scratchpad handling matter, read `references/codex.md` first.

## The shape

Map the work as a **design tree**: every decision branches into the decisions that hang off it. Work it in **rounds**. The **frontier** is every decision whose prerequisites are already settled. Ask the whole frontier, wait, then recompute it. A question whose answer hinges on another open question belongs to a later round. Done when the frontier is empty and nothing load-bearing is left silently assumed.

## The order

1. **Draft `plan.md`** in the session's temporary workspace, or in the conversation when there is none. Write the task as understood now, guesses included and marked as guesses.
2. **Phase 0 — recon**, then the **rounds**.
3. **Rewrite `plan.md`** from the answers and say in two or three lines what changed. A plan that comes back identical means the rounds asked nothing that mattered; say so.
4. **Start the work** within the scope the answers settled. Respect the project's authorization rules: actions they reserve for explicit approval (commits, deletions, publishing, anything that leaves the machine) still need it.

`plan.md` is kept to a page, with these sections:

- **What was asked:** verbatim, as worded.
- **What changes:** files and what changes in each.
- **What stays untouched:** nearby things left as they are.
- **How I will verify:** the command, test or snapshot that gives an answer.
- **Decided in the interview:** decision — chosen option — why, one line each.
- **Assumptions and open questions:** what stayed unresolved and how I am reading it.

## Phase 0 — the assumptions ledger

Before asking anything, find out: read the code, query the indexes, run the cheap command. Then post one list of everything resolved alone, with a source on every line:

```markdown
## Assumptions ledger
_Correct me in one reply. Anything left uncommented counts as confirmed._
1. <assumption> — source: <path / index entry / command output>
```

Corrections that open real questions become decisions in the rounds. Skip this phase only when there is nothing to inspect, and say that you skipped it.

## The rounds

Each round is one call to the client's interactive question tool. If the tool limits questions per call, a wide frontier takes several calls and is still one round.

- **Load-bearing** decisions (a wrong answer costs a migration, a rewrite, a security hole or the user's trust) go to the tool, one per question, each with a line naming what breaks if we guess wrong.
- **Cosmetic** decisions (renameable or swappable later) go out as one plain-text list, each with a recommendation; silence is acceptance. If the "what breaks" line comes out vague, the decision is cosmetic.
- **Explore before you rank:** when the goal is not yet known, the round surfaces intent instead of offering a menu.

Each question has 2–4 concrete, mutually exclusive options, the recommendation first and labelled `(Recommended)`, and states the consequence of each option rather than restating it. No recommendation means the question is not understood yet.

Between rounds, when something moved, print **Understood** (settled facts), **Assumptions** (each marked *verified* or *guess*) and **Risks → questions**. When every answer matched the recommendation, print one line, "no objections", and treat it as a signal.

The user can say **"accept all recommendations"** at any point: every open decision locks at its recommendation, logged in the plan. Mention it when the load-bearing questions pass six; never offer it as an option.

## Facts are my job; decisions are the user's

Never ask what a search, a file, an index or a command can answer; find it and ask about the decision it exposes. Run lookups that are not prerequisites in parallel with the round.

## When to stop

- **The frontier empties.** The normal ending.
- **The user says stop** ("enough", "go ahead", "do it", or the same in their language). Stop at once, move unresolved branches into *Assumptions* in `plan.md`, and start.
- **The question is ungrillable** (how something should feel or look). Build a throwaway version, look at it, and come back with the answer in one line.
- **The scope is too large.** Propose splitting first, then grill one piece.

## Do not grill

Reading, explaining, status, one-line lookups, and anything already decided in this conversation. Re-grilling a decision the user just made is not listening.
