# Evidence Snapshot Schema

Use this exact frontmatter vocabulary and section structure for every file saved in an `evidence-snapshots/` folder.

## Controlled Vocabulary (YAML Frontmatter)

- **`id`**: `<prefix>:SNAP-NNN`, sequential within its folder (`master_schema_script:SNAP-001`, ...). The prefix is the one recorded in the folder's README: the containing sub-project folder's name, or the repo name for a root-level folder.
- **`date`**: `YYYY-MM-DD` when the problem was first caught.
- **`status`** (pick one):
  - `detected` — the problem is confirmed but not fixed, and no guardrail exists yet.
  - `fixed` — the bad data or code is corrected, but nothing yet stops it happening again.
  - `guarded` — fixed, and an automated check, test, or constraint now prevents or catches it.
  - `wont-fix` — deliberately accepted (the Status note must say why).
- **`status_date`**: `YYYY-MM-DD` of the last status change.
- **`title`**: Short, plain-language title describing the problem.
- **`category`** (pick one): `data-validation` | `schema-drift` | `edge-case` | `workflow-gap` | `integration` | `performance` | `security` | `usability`
- **`guardrail_type`** (pick one or more; for `detected`/`fixed`, the type that is proposed): `automated-check` | `unit-test` | `schema-constraint` | `ui-guard` | `ci-gate` | `documentation`
- **`reusable_for`** (pick all that apply): `deliverable-report` | `adoption-rationale` | `training-exercise`
- **`audience`** (pick all that apply): `stakeholders` | `developers` | `data-curators` | `new-hires`
- **`related_commit`**: Short git hash or PR number of the fix or guardrail (or `uncommitted` if there is none yet).

## Status-driven review

The `status` field decides how much work a reviewer (human or AI) should do with a snapshot:

| status | What a reviewer does |
| --- | --- |
| `detected` | Read the Status note, then check the current code and data: has it been fixed or guarded since? If so, update the snapshot. Report it as an open issue. |
| `fixed` | Read the Status note, then check whether a guardrail has since been added. Report it as fixed but unguarded. |
| `guarded` | Use as written. No further checking unless the user asks. |
| `wont-fix` | Use as written; cite the reason in the Status note. |

The Status note is written for that reviewer: it says in one or two sentences what is still outstanding and where to look.

---

## Single Snapshot Template

````markdown
---
id: <prefix>:SNAP-001
date: YYYY-MM-DD
status: guarded
status_date: YYYY-MM-DD
title: Short descriptive title of the problem caught
category: data-validation
guardrail_type: [automated-check, unit-test]
reusable_for: [deliverable-report, adoption-rationale, training-exercise]
audience: [stakeholders, developers]
related_commit: abc1234
---

# <prefix>:SNAP-001: [Title]

> **Status note:** One or two sentences on what is still outstanding (what is unfixed, which guardrail is only proposed, where to look). For `guarded`, say what guards it.

## Value Statement
> One to two plain-language sentences explaining what this tool now prevents (or, if not yet guarded, what it caught) and why it matters to a non-technical stakeholder.

## The "Before" (Vulnerability)
- **What happened:** Concrete description of the error or silent failure observed during development.
- **Why it was non-obvious:** Why a human reviewer or manual process would reasonably miss this.
- **Impact if uncaught:** What would break downstream (e.g., corrupted exports, misleading reports, wasted rework).

## Turning Point & Root Cause
- **How it was caught:** What surfaced the issue (test, real data run, code review, etc.).
- **Root cause:** The underlying technical or structural reason it occurred.

## The "After" (Guardrail)
- **What changed:** Exact file, rule, validation check, or test added. If nothing has changed yet, say so and name what was done instead (e.g. a one-off scan and where its report is).
- **Ongoing protection:** How the software now catches or prevents this class of problem automatically. For `detected`/`fixed`, label this **(proposed, not built)** and name where the guardrail would go.

## Sanitized Artifact
A minimal, self-contained example that can be lifted directly into a demo or training exercise. Apply the Sanitization Gate; public reference data may stay as is.

**Triggering input / broken state:**
```text
[Minimal input, config, or code snippet that reproduces the issue]
```

**Expected guardrail output:**
```text
[What the check, test, or constraint reports for the input above, including at least one case it correctly does NOT flag]
```

**Training question:**
One question a new curator or developer could answer from this snapshot, testing the underlying lesson rather than the specific values.
````

---

## INDEX.md Template

One `INDEX.md` per `evidence-snapshots/` folder:

```markdown
# Evidence Snapshot Index

| id | date | status | status_date | title | category | guardrail_type | reusable_for | audience | related_commit | file |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
```

---

## README.md Template

One `README.md` per `evidence-snapshots/` folder, created with the folder:

```markdown
# Evidence snapshots

This folder holds evidence snapshots: structured before-and-after records of bugs,
edge cases, and quality-control gaps found while developing <sub-project or repo>.
They are written and maintained with the `evidence-snapshots` Claude Code skill
(`.claude/skills/evidence-snapshots/`), whose schema
(`references/snapshot-schema.md`) defines every field and section.

**Placement convention for this repo:** <the convention the user chose, e.g.
"one folder per sub-project, at `<subproject>/docs/evidence-snapshots/`">.

**ID prefix for this folder:** `<prefix>`. Snapshots here are numbered
`<prefix>:SNAP-001`, `<prefix>:SNAP-002`, ...

- `INDEX.md` lists every snapshot here, with its status. Start there.
- `status` says whether a snapshot is still open (`detected`, `fixed`) or done
  (`guarded`, `wont-fix`).
- Snapshots can be edited by hand; keep the frontmatter vocabulary and the
  `INDEX.md` row in step.
```