---
description: Warm up a session in Plan mode by reading CLAUDE.md, the active HANDOFF.md, and current Git state.
argument-hint: "[subproject]"
---
<!-- version: 1.1.0 | updated: 2026-12-17 -->

Warm up cleanly in **Plan mode** (do not edit any files until the user approves the plan).

## Steps

1. **Read repository guidance:**
   - Read `CLAUDE.md` to confirm `Layout` (`single` vs `multi-subproject`), decision log path, commit conventions (including the Scope glossary), and hard rules.

2. **Resolve the target `HANDOFF.md`:**
   - Take the handoff location from the `Session handoff` line in `CLAUDE.md` (the repo's own convention wins). Only if `CLAUDE.md` gives none, fall back to `docs/HANDOFF.md` (`single`) or `<subproject>/docs/HANDOFF.md` (`multi-subproject`).
   - Search for existing `HANDOFF.md` files in the repo (ignoring `.claude/templates/`).
   - If `Layout` is `single`: target the single handoff path.
   - If `Layout` is `multi-subproject`:
     - If `$ARGUMENTS` names a subproject (or matches a Scope glossary alias), target that subproject's handoff path.
     - Otherwise, check the current Git branch name (`git branch --show-current`) and `git status --short` for an obvious single subproject match.
     - If still ambiguous, display a compact table of discovered `HANDOFF.md` files (`subproject`, `current stage`, `last updated`) and ask which one to resume, then stop and wait.
   - If the target `HANDOFF.md` does not exist yet, offer to initialize it from `.claude/templates/HANDOFF.template.md` after reading `<subproject>/README.md` (if present).

3. **Load minimal active context:**
   - Read the target `HANDOFF.md` and (if `multi-subproject`) `<subproject>/README.md`.
   - Do **not** load full historical design docs or all evidence snapshots unless needed for Next Action #1.
   - If the decision log is a `.tsv`, run `python .claude/skills/decision-log/scripts/check_decision_log.py <log>`. Exit 3 means it is not in the skill's format yet: mention once that it can be converted. Otherwise include its summary line in the briefing, and add `--open` rows (open questions and `(proposed)` decisions awaiting approval) only if they bear on Next Action #1. Never read the whole log.
   - Read `Kit reports:` from `CLAUDE.md` (the first backticked path, ignoring any trailing comment; default `docs/kit-reports/`). If that folder exists and this is not the kit itself (both `.claude/setup/kit-files.json` and `docs/kit-reports/inbox/` exist), count the `*_KR-*.md` files whose front matter has `submitted: no`. If any, add one line to the briefing ("N kit reports not yet submitted"). Do not read the reports' bodies.

4. **Verify Git ground truth:**
   - Run `git status --short` and `git log -n 5 --oneline`.
   - Compare actual `HEAD` and working-tree state against `HANDOFF.md`.
     - `HANDOFF.md` records the commit *before* the one that saves it, so the recorded hash normally trails `HEAD` by one. If `HEAD` is exactly one commit after the recorded hash (`git rev-list --count <recorded>..HEAD` is `1`) and that commit changes only wrap-up outputs (`HANDOFF.md`, the decision log, `evidence-snapshots/`, the kit reports folder), treat it as expected: do not report it as a discrepancy. Note `HEAD`'s short hash to record on the next update.
     - The same goes for any upstream line in `HANDOFF.md`: it was written before the wrap-up commit was pushed, so check the real state with `git status -sb` and report only what is actually unpushed now.
   - If `HANDOFF.md` marked `Pending commit: yes` and the commit has now landed, note the real short hash to record on the next update.
   - If `HANDOFF.md` lists open `detected`/`fixed` Evidence Snapshots (or any snapshot with `related_commit: uncommitted` whose commit has now landed), read **only** that folder's `evidence-snapshots/INDEX.md` (index-first) and note whether `related_commit` should be backfilled.

5. **Surface any startup workflow updates:**
   - If the `SessionStart` update check reported newer skill/command versions from `agentic-dev-kit`, mention them in 1–2 lines and ask whether to run `/sync-workflow` now or defer.

6. **Present the startup briefing & plan:**
   - Concise summary: active branch, git clean/dirty state, current stage, and any discrepancies from `HANDOFF.md`.
   - Concrete, step-by-step plan for **Next Action #1** from `HANDOFF.md` (naming exact files/commands).
   - Stop and ask for approval before editing files or running state-changing scripts.