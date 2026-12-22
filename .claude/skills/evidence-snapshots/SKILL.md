---
name: evidence-snapshots
description: Capture structured before-and-after snapshots of bugs, edge cases, and quality control guardrails discovered during development, and roll them up into stakeholder value reports, tool adoption rationales, or reusable training exercises. Use when the user asks to "snapshot this", "capture this lesson", "record this fix", or when wrapping up a session/branch, as well as when asked to summarize project value, justify tool adoption, or generate onboarding exercises from past snapshots.
metadata:
  version: "1.0.0"
  updated: "2026-12-15"
---

# Evidence Snapshots

This skill operates in two modes backed by a shared schema:
1. **Capture Mode** — Records a single problem-to-resolution arc as a reusable file in an `evidence-snapshots/` folder.
2. **Roll-Up Mode** — Synthesizes existing snapshots into reports, adoption rationales, or training exercises.

---

## Step 0: Locate the Snapshot Folder (every launch)

Where snapshots live depends on the repo's design, so never assume a path.

1. Search the repo for existing `evidence-snapshots/README.md` files.
2. **If one or more exist:** read them. Each README states the placement convention for this repo (for example, "one folder per sub-project, under `<subproject>/docs/evidence-snapshots/`"). Follow it, and pick the folder that belongs to the sub-project the snapshot is about.
3. **If none exist (first launch in this repo):** ask the user before writing anything:
   > *"Where should evidence snapshots live in this repo? For example one folder at the repo root, or one per sub-project (e.g. `<subproject>/docs/evidence-snapshots/`)."*
   Then create the folder with a `README.md` (template in `references/snapshot-schema.md`) that records the placement convention the user chose, the folder's **ID prefix**, and names this skill as the source of the files.
4. **If the convention is per sub-project and the target sub-project has no folder yet:** create it with the same README, without asking again.

The folder name is always `evidence-snapshots/`. Never use a bare `snapshots/`, which is ambiguous.

**ID prefix:** every folder has a prefix, recorded in its README: the name of the sub-project folder that contains it (e.g. `master_schema_script`), or the repo name if the folder is at the repo root. Snapshot IDs always carry it, so they are unique across the repo.

---

## Mode 1: Capture Mode

**Triggers:**
- Explicit request: *"snapshot this"*, *"capture what we just fixed"*, *"log this as an example"*.
- Pre-checkout / session wrap-up: Before finalizing a branch or ending a session where a non-trivial bug, edge case, or validation gap was found or resolved, ask in 2 lines:
  > *"This session found [problem] and [added / proposed] [guardrail]. Want me to save an Evidence Snapshot before wrapping up?"*

### Capture Workflow
1. **Load the schema:** Read `references/snapshot-schema.md` before drafting.
2. **Locate the folder:** Run Step 0.
3. **Reconstruct the arc:** Inspect the current conversation history and recent `git diff` / commit messages to trace:
   - What failed (or nearly slipped through).
   - How it was caught and what the root cause was.
   - What guardrail now prevents it, or what guardrail is proposed if none exists yet.
4. **Set the status honestly:** `detected`, `fixed`, `guarded`, or `wont-fix` (definitions in the schema). Snapshots may be captured before anything is fixed; do not describe a proposed guardrail as built. Write the **Status note** under the title to say what is still outstanding.
5. **Run Quality Gates (mandatory before writing):**
   - **Sanitization Gate:** Remove real credentials, API keys, client/user names, private URLs, local machine paths, or sensitive records from the artifact block. Replace them with realistic synthetic data. Public reference data (country names, published ontology terms, public standards, field names from published specifications) does not need replacing; keep it if it makes the example clearer.
   - **Specificity Gate:** Reject generic platitudes (*"be more careful"*, *"double-check inputs"*). Name the exact mechanism (*"Added enum check in `validator.py`"* or *"Added regression test `test_null_date`"*). For a proposed guardrail, name where it would go.
6. **Write the snapshot file:**
   - Save to `<snapshot folder>/YYYY-MM-DD-<short-slug>.md` using the exact frontmatter and headings in `references/snapshot-schema.md`.
   - Assign the next ID from that folder's `INDEX.md`, as `<prefix>:SNAP-NNN` (start at `<prefix>:SNAP-001` if none exists). Record and cite the full ID everywhere: frontmatter, title heading, index row, roll-ups.
7. **Update the index:** Append a matching row to that folder's `INDEX.md` (create it with the header table from the schema if missing).
8. **Confirm concisely:** Report the file path, snapshot ID, status, and one-line value statement.

### Updating an Existing Snapshot
When a snapshot's problem is later fixed or guarded, update that snapshot in place: change `status` and `status_date`, rewrite the Status note, fill in the "After" section with the real mechanism and commit, and update its `INDEX.md` row. Do not create a second snapshot for the same issue.

---

## Mode 2: Roll-Up Mode

**Triggers:**
- Requests to summarize what a project/tool has caught, draft a stakeholder deliverable, build an adoption rationale, or create training/onboarding exercises from past work.

### Roll-Up Workflow
1. **Locate the folders:** Run Step 0 (read-only: do not create folders in Roll-Up Mode).
2. **Index-first filtering:** Read each relevant `INDEX.md` first. Do **not** read every snapshot file in the directory.
3. **Select relevant snapshots:** Filter rows by date range, `status`, `category`, `guardrail_type`, or `reusable_for` tags matching the user's request. Open only the selected snapshot files (typically 3–10).
4. **Let status decide how far to review:** see "Status-driven review" in the schema. Only `detected` and `fixed` snapshots need checking against the current code; `guarded` and `wont-fix` snapshots are used as written.
5. **Load the matching roll-up template:**
   - Stakeholder / QC report → `references/rollup-deliverable.md`
   - Tool justification / pitch → `references/rollup-rationale.md`
   - Onboarding / quiz / worked examples → `references/rollup-exercise.md`
   *(If a template file is not present yet, structure the output cleanly using the snapshot sections and cite each full `<prefix>:SNAP-NNN` ID.)*
6. **Synthesize:** Combine the selected snapshots into the requested deliverable. Always reference the full source IDs (`<prefix>:SNAP-NNN`) so claims remain auditable back to real project evidence. Do not present a `detected` or `fixed` snapshot as a prevented problem; say what is still open.