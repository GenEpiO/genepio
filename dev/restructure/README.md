# Restructuring documents

This folder holds the planning documents for restructuring the GenEpiO repository: what we plan to do, in what order, and why. New here? Read `roadmap.md` first, then `phase-1-plan.md`.

As of 2026-12-22 the plans are proposed and nothing is assigned. The **Status** line at the top of each document has the current state.

## How the files fit together

```mermaid
flowchart TD
    subgraph planning["Planning documents"]
        roadmap["<b>roadmap.md</b><br/>All three phases,<br/>zoomed out"]
        plan["<b>phase-1-plan.md</b><br/>Phase 1 in detail,<br/>with discussion notes"]
        todo["<b>phase-1-todo.md</b><br/>Simple task list"]
        issues["<b>phase-1-issues.md</b><br/>Same tasks, plus<br/>blockers and checks"]
        roadmap -->|"zooms in on Phase 1"| plan
        plan -->|"tasks to tick off"| todo
        plan -->|"tasks as GitHub issues"| issues
    end
    decisions[("<b>decisions.tsv</b><br/>Decision log, cited in<br/>every planning document<br/>by number (D012)")]
    github["<b>GitHub</b><br/>Phase 1 milestone<br/>and issues"]
    planning -.-> decisions
    issues -->|"used to create"| github
```

## What each file is for

The last column follows one piece of work, the SSSOM component, through all five files.

| File | What it holds | What it says about the SSSOM component |
|---|---|---|
| [`roadmap.md`](roadmap.md) | All three phases, and where existing GitHub issues fit | It is Work Stream 3 in Phase 1; managing synonymy in SSSOM waits for Phase 3 |
| [`phase-1-plan.md`](phase-1-plan.md) | Phase 1 in detail: principles, the seven work streams, the reasoning and discussion notes | Why it is needed, what is in and out of scope, and what it depends on |
| [`phase-1-todo.md`](phase-1-todo.md) | The Phase 1 tasks as a plain checklist | The tasks, under `3a` and `3b` |
| [`phase-1-issues.md`](phase-1-issues.md) | The same tasks written up as proposed GitHub issues, with blockers, related issues, branch names and merge checks | `3a` is blocked by `1a`, links #103 and #126, and must pass check `X1` before merging |
| [`decisions.tsv`](decisions.tsv) | The decision log: one row per decision, with the reason, the cost if wrong and the status | D019 records the scope and the reason for it |

## Codes used in these files

| Code | Meaning |
|---|---|
| Work Stream 1–7 | A group of related Phase 1 work; not an issue itself |
| `1a`, `3b` | A proposed issue: the number is its work stream |
| `P1` | The overarching issue that links all the Phase 1 issues |
| `X1` | The Published Content Preservation Check, which confirms that a branch loses no published terms or content |
| D012 | A row in `decisions.tsv` |
| #139 | An existing GitHub issue |
| `genepio:SNAP-002` | An Evidence Snapshot, in `dev/evidence-snapshots/` |

## Keeping the files in step

- **Changing a task:** edit it in both `phase-1-todo.md` and `phase-1-issues.md`.
- **Changing a blocker:** in `phase-1-issues.md`, edit both the overview tree and the issue's "Blocked by" line.
- **Making a structural change:** log the decision in `decisions.tsv` first, then cite its number in the plan.

## Why this is in `dev/`

`dev/` is for internal working documents. `docs/` is published as the GitHub Pages site, so planning files stay out of it (D006). `dev/` is still public on GitHub, so meeting transcripts and raw notes are never committed (D011).
