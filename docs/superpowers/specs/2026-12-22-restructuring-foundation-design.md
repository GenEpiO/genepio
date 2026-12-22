# GenEpiO Repo Restructuring — Foundation Design

**Date:** 2026-12-22  
**Branch:** `rhi-refactor-templates-components`  
**Author:** Rhiannon Cameron

---

## Intent and Why

GenEpiO has migrated to ODK v1.6.1 and is transitioning to a templates + components workflow, but the transition is incomplete. Several work streams need to run in parallel (template renames, orphan cleanup, SSSOM component, import splits), and multiple contributors — including Damion — need to follow what's changing and why.

This branch delivers the **coordination infrastructure** only: shared planning docs, a decision log, and a project-level decision-log skill. The actual ontology restructuring happens on subsequent branches, using the decision log to record choices as they're made.

---

## Goals

- Create `docs/restructure/` with `plan.md`, `todo.md`, and `decisions.tsv`
- Install the decision-log skill at project level (`.claude/skills/decision-log/`, copied from `cmrn-rhi/agentic-dev-kit`)
- Update `CLAUDE.md` to reference the decision log file location and the skill
- Seed `decisions.tsv` with the approach decisions made during this planning session
- Fix two errors in `src/templates/README.md`: (1) stray `]` on the `robot_temp_envo.tsv` row (`planned_obsolescence.ofn]` → `planned_obsolescence.ofn`), (2) tab name wrong for `robot_temp_general.tsv` (`temp_mint` → `temp_general`)
- Leave the branch in a mergeable state as the foundation PR

---

## Non-Goals

- Renaming template files to `robot_{category}_{name}.tsv` — execution branch
- Auditing and migrating `term_mapping.owl`, `mapping_import.owl`, `model_import.owl` — execution branch
- Creating the `sssom.ofn` / `planned_obsolescence.ofn` components — execution branch
- Splitting MONDO + ENVO from `general_ontofox.txt` — execution branch
- Adding NCBO import — execution branch
- Final team review (after all execution branches merge): deciding which templates/components should be absorbed into `genepio-edit.ofn` and whether any terms currently in the main file should be extracted into templates or components — post-merge milestone

---

## Anti-Goals

- Using Claude Docs (claude.ai) as the canonical home for planning docs — everything lives in the repo
- Making CLAUDE.md a comprehensive ontology guide (it already is; we're adding one section only)
- Installing the decision-log skill per-user instead of per-project

---

## Constraints

- The decision-log skill files must be **copied** from `https://github.com/cmrn-rhi/agentic-dev-kit/tree/main/.claude/skills/decision-log` into this repo — not symlinked or installed as a package. Files to copy: `SKILL.md`, `references/decision-log-schema.md`, `scripts/check_decision_log.py`, `tests/test_check_decision_log.py`
- CLAUDE.md is project-level and checked in; the decision log location must be a repo-relative path
- `docs/` already has mkdocs content (`cite.md`, `contributing.md`, `odk-workflows/`); new files go under `docs/restructure/` to avoid collisions
- `.claude/` already exists with `settings.local.json`; the skill directory goes in `.claude/skills/decision-log/`
- The decision log TSV uses the schema from `decision-log-schema.md`: 12 columns, append-only, IDs as D001/D002/etc., statuses: open/proposed/decided/superseded/withdrawn

---

## Approaches

### A — Where planning docs live
**A.1 Committed files in `docs/restructure/`** ✓ (selected)  
**A.2 Claude Docs for plan + tracker, committed TSV for decision log** (rejected — plan should travel with the repo and be reviewable in PRs)

### B — Decision-log skill scope
**B.1 Project-level skill in `.claude/skills/decision-log/`** ✓ (selected)  
**B.2 Personal install only** (rejected — user requirement: shareable with everyone on the repo)

### C — Execution sequencing
**C.2 This branch = foundation only; separate branches for execution** ✓ (selected)  
**C.1 This branch finishes all restructuring** (rejected — restructuring touches many parts of the ontology; smaller reviewable PRs with logged decisions is preferred)  
**C.3 Docs + skill now, then continue executing on this branch** (rejected — cleaner to keep branch scope narrow)

---

## What Gets Built

### `docs/restructure/plan.md`
A human-readable summary of the four execution work streams, with enough context for all contributors (including Damion). Covers: what's changing, why, and which branch handles what. Not a task list — that's `todo.md`.

### `docs/restructure/todo.md`
Pending decisions and next actions per work stream. Format: Markdown checklist grouped by work stream. Tracks what's decided vs. still open.

Must include: a note that the `temp_mint` tab in the GENEPIO_ROBOT Tables gSheet needs to be renamed to `temp_general` (to match the corrected template README), to be done as part of the template-rename execution branch.

### `docs/restructure/decisions.tsv`
Decision log in the standard 12-column TSV schema. Seeded with approach decisions from this planning session (A.1, B.1, C.2, plus any structural decisions already captured in the branch READMEs). `decided_by` for seeded rows: `agent-accepted` (Claude proposed, Rhiannon approved).

**Depth convention:** Full rows (including `alternatives` and `cost_if_wrong`) for structural decisions that affect the build pipeline or would be expensive to reverse (template naming, import splitting, component wiring, merge-vs-extract calls). Lean rows (required fields only) for minor implementation calls (file placement, typo fixes, wording choices). This convention should be noted in a comment at the top of the TSV.

### `.claude/skills/decision-log/`
Four files copied verbatim from `cmrn-rhi/agentic-dev-kit`:
- `SKILL.md`
- `references/decision-log-schema.md`
- `scripts/check_decision_log.py`
- `tests/test_check_decision_log.py`

### `CLAUDE.md` additions
One new section added to the existing file. Location: near the end, before or after Memory/Java settings. Content:
- The repo-relative path to the decision log: `docs/restructure/decisions.tsv`
- A note that the `decision-log` skill is available at `.claude/skills/decision-log/SKILL.md`
- One-line description of when to use it (before making structural changes to the ontology)

### `src/templates/README.md` typo fix
Minor correction only — no content changes.

---

## What's Left to the Builder

- Fix both errors in `src/templates/README.md` (stray `]` and `temp_mint` → `temp_general`)
- Write the `plan.md` prose: summarize the five work streams (template rename, orphan audit, SSSOM component, import split, final team review) based on the README content and this design
- Write the initial `todo.md` entries: one section per work stream, using the non-goals list as the pending item set; include the gSheet `temp_mint` → `temp_general` rename note under the template-rename section
- Seed `decisions.tsv` with the approach decisions from this session (A.1, B.1, C.2 at minimum); use full rows for all three since they are structural
- Decide exact placement and wording of the CLAUDE.md additions (after Memory/Java settings is fine as a default)
