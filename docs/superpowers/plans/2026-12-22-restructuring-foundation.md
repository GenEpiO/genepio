# Restructuring Foundation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver the coordination infrastructure for the GenEpiO repo restructuring: planning docs, a decision log, and a project-level decision-log skill — leaving the branch ready to merge as the foundation PR.

**Architecture:** Four independent file-system operations (README fix, skill install + CLAUDE.md update, decisions.tsv, plan/todo docs) committed separately. No build pipeline changes on this branch. The decision-log skill is copied verbatim from an external repo and validated by running its own check script against the seeded TSV.

**Tech Stack:** Markdown, TSV (UTF-8, tab-separated), Python 3 (check script), git

**Spec:** `docs/superpowers/specs/2026-12-22-restructuring-foundation-design.md`

## Global Constraints

- Branch: `rhi-refactor-templates-components` — no changes to build pipeline files (`genepio-odk.yaml`, `Makefile`, `genepio-edit.ofn`) on this branch
- Decision log lives at exactly `docs/restructure/decisions.tsv` — this path is what goes into CLAUDE.md; must match precisely
- Decision log TSV: UTF-8 without BOM, tab-separated, 12 columns in schema order: `id`, `date`, `area`, `decision`, `reason`, `cost_if_wrong`, `decided_by`, `status`, `supersedes`, `related`, `notes_editable`, `source`
- Skill files copied verbatim from `https://raw.githubusercontent.com/cmrn-rhi/agentic-dev-kit/main/.claude/skills/decision-log/` — do not edit contents
- All seed rows: `decided_by` = `agent-accepted`, `date` = `2026-12-22`, `status` = `decided`
- Seed rows D001–D003 use full rows (all 12 columns); D004–D005 use full rows (structural decisions)
- `source` for all seed rows: `docs/superpowers/specs/2026-12-22-restructuring-foundation-design.md` (except D004, which sources from `src/templates/README.md`)

## Review Focus

- **TSV header typo:** Column names must exactly match the schema (`cost_if_wrong` not `cost-if-wrong`, etc.); a single wrong header causes exit code 3. Add a header-only test in Task 4 step 2.
- **CLAUDE.md path drift:** The decision log path in CLAUDE.md must be `docs/restructure/decisions.tsv` — not an absolute path, not `./docs/...`. Verify by grepping after the edit in Task 3.
- **Cross-reference integrity:** Seed rows D001–D003 reference each other in the `related` field; the check script validates these cross-references. All three rows must be written before running validation. Covered in Task 4 step 7.
- **Design doc committed:** Seed row `source` fields point to the design doc at `docs/superpowers/specs/2026-12-22-restructuring-foundation-design.md`. This file must be committed on the branch before the TSV source references resolve — it was written during brainstorming and lives in `docs/superpowers/specs/`. Confirm it is tracked in Task 4 step 1.
- **Check script working directory:** Run the check script from the repo root (`/Users/rcameron/Documents/GitHub/genepio`), not from within the skill directory, so its upward config search terminates correctly at `.git`.

---

### Task 1: Fix `src/templates/README.md` errors

**Files:**
- Modify: `src/templates/README.md`

**Interfaces:**
- Produces: nothing consumed by later tasks

- [ ] **Step 1: Fix the stray `]` on the `robot_temp_envo.tsv` row**

  In `src/templates/README.md`, find the row for `robot_temp_envo.tsv`. Change `planned_obsolescence.ofn]` to `planned_obsolescence.ofn` (remove the trailing `]`).

- [ ] **Step 2: Fix the tab name for `robot_temp_general.tsv`**

  In the same file, find the row for `robot_temp_general.tsv`. Change the Source Tab Name cell from `temp_mint` to `temp_general`.

- [ ] **Step 3: Verify both fixes**

  Read `src/templates/README.md` lines 18–22. Confirm:
  - `robot_temp_envo.tsv` row ends with `temp_envo` (no trailing `]` on the component cell)
  - `robot_temp_general.tsv` row ends with `temp_general`

- [ ] **Step 4: Commit**

  ```bash
  git add src/templates/README.md
  git commit -m "fix: correct two errors in templates README (stray bracket, temp_mint → temp_general)"
  ```

---

### Task 2: Install decision-log skill and update CLAUDE.md

**Files:**
- Create: `.claude/skills/decision-log/SKILL.md`
- Create: `.claude/skills/decision-log/references/decision-log-schema.md`
- Create: `.claude/skills/decision-log/scripts/check_decision_log.py`
- Create: `.claude/skills/decision-log/tests/test_check_decision_log.py`
- Modify: `CLAUDE.md`

**Interfaces:**
- Produces: `python .claude/skills/decision-log/scripts/check_decision_log.py <tsv>` — used in Task 4

- [ ] **Step 1: Create skill directory structure**

  ```bash
  mkdir -p .claude/skills/decision-log/references
  mkdir -p .claude/skills/decision-log/scripts
  mkdir -p .claude/skills/decision-log/tests
  ```

- [ ] **Step 2: Fetch and write `SKILL.md`**

  Fetch from `https://raw.githubusercontent.com/cmrn-rhi/agentic-dev-kit/main/.claude/skills/decision-log/SKILL.md` and write verbatim to `.claude/skills/decision-log/SKILL.md`.

- [ ] **Step 3: Fetch and write `decision-log-schema.md`**

  Fetch from `https://raw.githubusercontent.com/cmrn-rhi/agentic-dev-kit/main/.claude/skills/decision-log/references/decision-log-schema.md` and write verbatim to `.claude/skills/decision-log/references/decision-log-schema.md`.

- [ ] **Step 4: Fetch and write `check_decision_log.py`**

  Fetch from `https://raw.githubusercontent.com/cmrn-rhi/agentic-dev-kit/main/.claude/skills/decision-log/scripts/check_decision_log.py` and write verbatim to `.claude/skills/decision-log/scripts/check_decision_log.py`.

- [ ] **Step 5: Fetch and write `test_check_decision_log.py`**

  Fetch from `https://raw.githubusercontent.com/cmrn-rhi/agentic-dev-kit/main/.claude/skills/decision-log/tests/test_check_decision_log.py` and write verbatim to `.claude/skills/decision-log/tests/test_check_decision_log.py`.

- [ ] **Step 6: Verify check script is runnable**

  Run from repo root:
  ```bash
  python .claude/skills/decision-log/scripts/check_decision_log.py --help
  ```
  Expected: usage message showing `log` positional argument and `--current`, `--open`, `--config` flags. Exit 0.

- [ ] **Step 7: Add decision log section to CLAUDE.md**

  Append the following section to `CLAUDE.md`, after the `## Memory / Java settings` section:

  ```markdown
  ## Decision Log

  Structural decisions about this repo are recorded in `docs/restructure/decisions.tsv`.

  Use the `decision-log` skill (`.claude/skills/decision-log/SKILL.md`) to log decisions before making structural changes to templates, components, imports, or the build pipeline. Validate the log at any time with:

  ```bash
  python .claude/skills/decision-log/scripts/check_decision_log.py docs/restructure/decisions.tsv
  ```
  ```

- [ ] **Step 8: Verify CLAUDE.md path reference**

  ```bash
  grep "docs/restructure/decisions.tsv" CLAUDE.md
  ```
  Expected: two matches (one in the prose, one in the code block).

- [ ] **Step 9: Commit**

  ```bash
  git add .claude/skills/decision-log/ CLAUDE.md
  git commit -m "feat: install decision-log skill and add decision log section to CLAUDE.md"
  ```

---

### Task 3: Create `docs/restructure/decisions.tsv`

**Files:**
- Create: `docs/restructure/decisions.tsv`

**Interfaces:**
- Consumes: check script from Task 2
- Produces: nothing consumed by later tasks

- [ ] **Step 1: Confirm design doc is tracked**

  ```bash
  git status docs/superpowers/specs/2026-12-22-restructuring-foundation-design.md
  ```
  Expected: file is tracked (not shown as untracked). If untracked, `git add` it now.

- [ ] **Step 2: Create `docs/restructure/` and write TSV with header only**

  ```bash
  mkdir -p docs/restructure
  ```

  Write `docs/restructure/decisions.tsv` with this header row (tab-separated, UTF-8, LF endings):

  ```
  id\tdate\tarea\tdecision\treason\tcost_if_wrong\tdecided_by\tstatus\tsupersedes\trelated\tnotes_editable\tsource
  ```

- [ ] **Step 3: Verify header passes check script**

  ```bash
  python .claude/skills/decision-log/scripts/check_decision_log.py docs/restructure/decisions.tsv
  ```
  Expected: exit 0 (empty log is valid after header).

- [ ] **Step 4: Append seed row D001 (docs format decision)**

  Append this row (tab-separated):

  | field | value |
  |---|---|
  | id | `D001` |
  | date | `2026-12-22` |
  | area | `workflow` |
  | decision | `Planning docs live as committed files in docs/restructure/ (plan.md, todo.md, decisions.tsv), not as Claude Docs` |
  | reason | `Docs should travel with the repo, be reviewable in PRs, and be accessible to all contributors without claude.ai access` |
  | cost_if_wrong | `Plan becomes fragmented from the codebase; harder for Damion and new contributors to find context` |
  | decided_by | `agent-accepted` |
  | status | `decided` |
  | supersedes | *(empty)* |
  | related | `D002\tD003` |
  | notes_editable | *(empty)* |
  | source | `docs/superpowers/specs/2026-12-22-restructuring-foundation-design.md` |

  Note: `related` is a single cell value. Use comma-space as the multi-value separator: `D002, D003`. Verify the separator is correct against `decision-log-schema.md` after fetching it in Task 2.

- [ ] **Step 5: Append seed row D002 (skill scope decision)**

  | field | value |
  |---|---|
  | id | `D002` |
  | date | `2026-12-22` |
  | area | `tooling` |
  | decision | `Decision-log skill installed at project level in .claude/skills/decision-log/, referenced in CLAUDE.md` |
  | reason | `All contributors using Claude Code on this repo should have the skill available automatically without a personal install` |
  | cost_if_wrong | `Decisions go unlogged; contributors make the same structural choices repeatedly without traceability` |
  | decided_by | `agent-accepted` |
  | status | `decided` |
  | supersedes | *(empty)* |
  | related | `D001, D003` |
  | notes_editable | *(empty)* |
  | source | `docs/superpowers/specs/2026-12-22-restructuring-foundation-design.md` |

- [ ] **Step 6: Append seed row D003 (execution sequencing decision)**

  | field | value |
  |---|---|
  | id | `D003` |
  | date | `2026-12-22` |
  | area | `workflow` |
  | decision | `rhi-refactor-templates-components branch delivers foundation only; restructuring (template rename, orphan audit, SSSOM component, import split) executes on separate branches` |
  | reason | `Restructuring touches many parts of the ontology; smaller reviewable PRs with logged decisions preferred; cleaner history and easier rollback per work stream` |
  | cost_if_wrong | `Large undivided PR is harder to review and to roll back if one work stream has issues` |
  | decided_by | `agent-accepted` |
  | status | `decided` |
  | supersedes | *(empty)* |
  | related | `D001, D002` |
  | notes_editable | *(empty)* |
  | source | `docs/superpowers/specs/2026-12-22-restructuring-foundation-design.md` |

- [ ] **Step 7: Append seed row D004 (template naming convention)**

  | field | value |
  |---|---|
  | id | `D004` |
  | date | `2026-12-22` |
  | area | `templates` |
  | decision | `Template files follow naming convention robot_{category}_{name}.tsv; categories are: spec, temp, sssom, branch` |
  | reason | `Consistent naming ties each file to its gSheet tab and makes category membership obvious at a glance` |
  | cost_if_wrong | `Build pipeline breaks when genepio-odk.yaml template references don't match file names; gSheet sync becomes error-prone` |
  | decided_by | `agent-accepted` |
  | status | `decided` |
  | supersedes | *(empty)* |
  | related | *(empty)* |
  | notes_editable | `gSheet temp_mint tab must be renamed to temp_general as part of the template-rename execution branch` |
  | source | `src/templates/README.md` |

- [ ] **Step 8: Append seed row D005 (decision log depth convention)**

  | field | value |
  |---|---|
  | id | `D005` |
  | date | `2026-12-22` |
  | area | `workflow` |
  | decision | `Decision log uses full rows (all 12 columns) for structural decisions affecting the build pipeline; lean rows (required fields only) for minor implementation calls` |
  | reason | `Ontology decisions are expensive to reverse; Damion and future contributors need to reconstruct reasoning without being present` |
  | cost_if_wrong | *(empty — meta-decision, low stakes)* |
  | decided_by | `agent-accepted` |
  | status | `decided` |
  | supersedes | *(empty)* |
  | related | *(empty)* |
  | notes_editable | *(empty)* |
  | source | `docs/superpowers/specs/2026-12-22-restructuring-foundation-design.md` |

- [ ] **Step 9: Validate the full TSV**

  Run from repo root:
  ```bash
  python .claude/skills/decision-log/scripts/check_decision_log.py docs/restructure/decisions.tsv
  ```
  Expected: exit 0. If exit 1–3, fix errors before continuing.

- [ ] **Step 10: Commit**

  ```bash
  git add docs/restructure/decisions.tsv docs/superpowers/specs/2026-12-22-restructuring-foundation-design.md docs/superpowers/plans/2026-12-22-restructuring-foundation.md
  git commit -m "feat: add decision log seeded with foundation decisions"
  ```

---

### Task 4: Create `docs/restructure/plan.md` and `todo.md`

**Files:**
- Create: `docs/restructure/plan.md`
- Create: `docs/restructure/todo.md`

**Interfaces:**
- Produces: nothing consumed by later tasks

- [ ] **Step 1: Write `docs/restructure/plan.md`**

  Plain Markdown. No frontmatter. Audience: Damion and other contributors who weren't in the planning session. Cover these five work streams in order, 1–3 short paragraphs each:

  **Work Stream 1 — Template and component migration (branch: TBD)**
  Current template files (`specification.tsv` etc.) need renaming to `robot_{category}_{name}.tsv`. The `genepio-odk.yaml` template references and gSheet tab names must be updated to match. New component slots (`planned_obsolescence.ofn`) need to be wired in. The gSheet `temp_mint` tab must be renamed `temp_general`.

  **Work Stream 2 — Orphaned file audit (branch: TBD)**
  Three files in `src/ontology/imports/` are not imported anywhere: `term_mapping.owl`, `mapping_import.owl`, `model_import.owl`. Each needs a content review and a decision (integrate into new components, archive, or delete). `term_mapping.owl` has 104 annotation assertions from an old Protégé workspace and is the highest priority; a report to Damion is the first step.

  **Work Stream 3 — SSSOM component (branch: TBD)**
  Create `src/templates/robot_sssom.tsv` → `src/ontology/components/sssom.ofn`. This component handles: (a) cross-ontology term mappings currently in `term_mapping.owl` (after audit), (b) GENEPIO-internal replacement mappings for non-OBOF-compatible terms that aren't formally deprecated, and (c) deprecation linkage for imported terms whose upstream deprecation pathways aren't pulled in by MIREOT.

  **Work Stream 4 — Import management (branch: TBD)**
  `general_ontofox.txt` (3196 lines) contains ENVO (212 entries) and MONDO (47 entries) that should have their own ontofox files. Split these into `envo_ontofox.txt` and `mondo_ontofox.txt`, register as new import products in `genepio-odk.yaml`, and add a new NCBO import (either to general or its own file).

  **Work Stream 5 — Final team review (post-merge milestone)**
  After all execution branches are merged: team review to decide (a) whether any components should be absorbed back into `genepio-edit.ofn`, and (b) whether any terms currently hardcoded in the main file should be extracted into templates or components.

  End with a one-line pointer to the decision log: *"Decisions made during this restructuring are recorded in `docs/restructure/decisions.tsv`."*

- [ ] **Step 2: Write `docs/restructure/todo.md`**

  Plain Markdown checklist. One `##` section per work stream. Each section has: an open `- [ ]` per pending action, using the non-goals from the design doc as the source. Include:

  Under WS1 (templates):
  - `- [ ]` Rename template files to `robot_{category}_{name}.tsv`
  - `- [ ]` Update `genepio-odk.yaml` template references
  - `- [ ]` Rename gSheet `temp_mint` tab to `temp_general`
  - `- [ ]` Register `planned_obsolescence.ofn` in `genepio-odk.yaml`
  - `- [ ]` Confirm final set of templates and gSheet tabs with team

  Under WS2 (orphan audit):
  - `- [ ]` Generate content report for `term_mapping.owl` (share with Damion)
  - `- [ ]` Review `mapping_import.owl` and `model_import.owl`
  - `- [ ]` Scan for any other orphaned files in `src/ontology/imports/`
  - `- [ ]` Decision on each file: integrate, archive, or delete

  Under WS3 (SSSOM):
  - `- [ ]` Create `src/templates/robot_sssom.tsv`
  - `- [ ]` Register `sssom.ofn` in `genepio-odk.yaml`
  - `- [ ]` Migrate applicable content from `term_mapping.owl` (after WS2)
  - `- [ ]` Define SSSOM mapping types to use for internal GENEPIO replacements

  Under WS4 (imports):
  - `- [ ]` Create `envo_ontofox.txt` and extract ENVO entries from `general_ontofox.txt`
  - `- [ ]` Create `mondo_ontofox.txt` and extract MONDO entries from `general_ontofox.txt`
  - `- [ ]` Register `envo` and `mondo` as import products in `genepio-odk.yaml`
  - `- [ ]` Decide: NCBO as own file or add to general; create accordingly

  Under WS5 (final review):
  - `- [ ]` Schedule team review after all execution branches merge
  - `- [ ]` Decide: which components (if any) should merge back into `genepio-edit.ofn`
  - `- [ ]` Decide: which main-file terms (if any) should be extracted into templates/components

- [ ] **Step 3: Commit**

  ```bash
  git add docs/restructure/plan.md docs/restructure/todo.md
  git commit -m "docs: add restructuring plan and todo tracker"
  ```

---

### Task 5: Final verification

**Files:** none created or modified

- [ ] **Step 1: Verify all expected files are present**

  ```bash
  find docs/restructure docs/superpowers .claude/skills/decision-log -type f | sort
  ```
  Expected files:
  - `docs/restructure/decisions.tsv`
  - `docs/restructure/plan.md`
  - `docs/restructure/todo.md`
  - `docs/superpowers/plans/2026-12-22-restructuring-foundation.md`
  - `docs/superpowers/specs/2026-12-22-restructuring-foundation-design.md`
  - `.claude/skills/decision-log/SKILL.md`
  - `.claude/skills/decision-log/references/decision-log-schema.md`
  - `.claude/skills/decision-log/scripts/check_decision_log.py`
  - `.claude/skills/decision-log/tests/test_check_decision_log.py`

- [ ] **Step 2: Run final decision log validation**

  ```bash
  python .claude/skills/decision-log/scripts/check_decision_log.py docs/restructure/decisions.tsv
  ```
  Expected: exit 0.

- [ ] **Step 3: Verify CLAUDE.md decision log section**

  ```bash
  grep -A 8 "## Decision Log" CLAUDE.md
  ```
  Expected: section present with correct path `docs/restructure/decisions.tsv`.

- [ ] **Step 4: Confirm the 4 new commits appear in the branch log**

  ```bash
  git log --oneline -10
  ```
  Expected: the top entries include commits for (1) README fix, (2) skill + CLAUDE.md, (3) decisions.tsv, (4) plan + todo — in that order, most recent first.
