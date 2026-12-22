---
description: End or checkpoint a session — check Git hygiene, prompt for decision log, Evidence Snapshots & kit reports, update HANDOFF.md, draft a GitHub Desktop commit message, and advise /compact vs /clear.
argument-hint: "[subproject]"
---
<!-- version: 1.1.0 | updated: 2026-12-17 -->

Wrap up the current session or milestone cleanly. **Never run `git commit` or `git push`** — the user reviews and executes all commits in GitHub Desktop.

## Steps

1. **Inspect Git state:**
   - Run `git branch --show-current`, `git status --short`, `git diff --stat`, and `git log -n 8 --oneline`.
   - Determine the active `HANDOFF.md` from the `Session handoff` path in `CLAUDE.md`, together with `$ARGUMENTS`, the layout, or the folder containing modified files (ask if edits span multiple subprojects).
   - Flag any risky uncommitted state (e.g., manual curated edits mixed with script-generated derived updates, or modified immutable `input/` files).

2. **Decision log check:**
   - Check `CLAUDE.md` for the `Decision log` path. If set to `none` or a placeholder, skip (or note once if a placeholder is still unset).
   - Otherwise, evaluate whether this session finalized any non-trivial workflow, schema, or architecture decision.
   - If yes, follow the `decision-log` skill: preview the exact row(s) (restate-and-supersede for changed decisions), write only after confirmation, then run its checker and fix anything it reports.
   - A decision drafted but not yet approved goes in the log as `status: proposed`, not in a separate file. If the user approved a `proposed` or `open` row this session, resolve it by the skill's Rule 6.
   - If the log is not in the skill's format yet (not a `.tsv`, or the checker exits 3), propose a freeform entry in the log's existing style instead, never fix its rows in place, and offer conversion once per session.

3. **Evidence Snapshot check:**
   - If `.claude/skills/evidence-snapshots/` exists, evaluate whether this session discovered, fixed, or guarded a non-trivial bug, edge case, or QC gap (or changed the status of an existing snapshot).
   - If yes, ask the skill's 2-line prompt to capture a new snapshot or update an existing one in place. If the user confirms, follow the `evidence-snapshots` skill (including Sanitization and Specificity gates) before continuing.

4. **Kit report check:**
   - Only if `.claude/skills/kit-report/` exists and this is not the kit itself (the kit is the repo where both `.claude/setup/kit-files.json` and `docs/kit-reports/inbox/` exist; skip there), evaluate whether a kit command, skill, script or template misbehaved or was unclear this session.
   - If yes, ask: *"This session hit a problem with a kit tool ([component]: [one line]). Want me to write a kit report for agentic-dev-kit?"* If the user confirms, follow the `kit-report` skill. A new or updated report counts as a documentation file for step 5's commit-hash rule.

5. **Update `HANDOFF.md` (adaptive 1-commit / 2-commit handling):**
   - Keep `HANDOFF.md` compact (~60–80 lines max) and keep only the **last 3–5 entries** under `Recent Session Notes`.
   - **Adaptive commit-hash rule:**
     - If **only** documentation/handoff/snapshot files are uncommitted (the user already committed code/data changes in GitHub Desktop), set `Commit:` to the real `HEAD` short hash with `Pending commit: no` (and use that real hash for any snapshot `related_commit`).
     - If code or data changes are still uncommitted (single-commit flow), set `Commit:` to the current `HEAD` short hash (the base the pending changes sit on) with `Pending commit: yes` (and leave any brand-new snapshot's `related_commit: uncommitted` so `/warm-up` can backfill it after commit).
   - Refresh `Objective Status` with concrete observed counts (test pass/fail, strict check counts, open snapshot IDs, latest decision ID — never percentages), `Stage Checklist`, and `Next 1–3 Actions`.

6. **Draft the GitHub Desktop commit message:**
   - Follow the `CLAUDE.md` Conventional Commits + curation vocabulary (`feat`, `fix`, `data`, `derived`, `test`, `refactor`, `docs`, `chore`).
   - **Scope rule:** In `multi-subproject` repos, **always** include `(<scope>)` using the exact scope name from `CLAUDE.md`'s Scope glossary so history stays clear after branches merge. In `single` repos, `(<scope>)` is optional.
   - If uncommitted changes mix manual curated data edits (`data`) with script-generated outputs (`derived`) or unrelated refactors, recommend splitting them into separate commits in GitHub Desktop (checking/unchecking files) and draft one message per commit.
   - Output a copy-paste block:
     - **Summary** (target ≤ 50 chars, max 72)
     - **Description** (bulleted; include `Subproject: <folder>/` when helpful and cite decision/snapshot IDs if applicable)

7. **Context transition recommendation:**
   - If finishing a milestone or commit boundary: recommend committing in GitHub Desktop, then running **`/clear`** before the next task (and optionally tagging the commit in GitHub Desktop **History → Create Tag...** if the next step is a major migration or refactor).
   - If pausing mid-task without clearing: provide a ready-to-paste **`/compact <specific focus prompt>`** naming the exact active task, modified files, and constraints to preserve while dropping raw exploration/dumps.