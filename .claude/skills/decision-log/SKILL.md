---
name: decision-log
description: Record, look up, and convert project decisions in a checked TSV decision log (what is decided now, why, and what it replaced). Use when the user says "record this decision", "log that", "what did we decide about X", during /wrap-up's decision check, or when asked to convert, tidy, or check an existing decision log (TSV or decisions written as sections of a design doc).
metadata:
  version: "1.1.0"
  updated: "2026-12-17"
---

# Decision Log

A decision log is one TSV file per project (or per subproject) whose format is defined in
`references/decision-log-schema.md`. Read that reference before writing or converting
anything: it holds every column, allowed value, and rule. This file says what to do.

The checker does every mechanical check and is read-only:

```
python .claude/skills/decision-log/scripts/check_decision_log.py <log.tsv> [--current] [--open] [--config PATH]
```

Exit 0 = no errors (warnings allowed), 1 = errors, 2 = file or config unreadable,
3 = not in this format yet (header lacks one of the 12 columns; nothing else is checked).

## Step 1: Locate the log (every launch)

1. Read the `Decision log` line in `CLAUDE.md`.
   - `none` → stop; this repo keeps no decision log.
   - A placeholder or no line → say so once and ask where the log should live.
2. **Log not in this format yet** (the path is not `.tsv`, or the checker exits 3): never
   fix its rows in place, even though it may look close. Say once per session that it can
   be converted (Step 5), and otherwise propose entries in the log's existing style.
   A log is in format only when its header has all 12 columns (optional ones may be empty).
3. **File does not exist:** propose creating it with just the header row (column order
   from the reference) and create it after the user confirms.

## Step 2: Record a decision

1. Draft the exact row(s) as a short preview table, including any old row whose `status`
   becomes `superseded`. Follow the reference's rules, above all **restate and
   supersede**: a changed decision gets a new row stating the whole current decision.
2. Next ID = highest existing ID + 1, in the log's existing style (`D068` in a padded log,
   `D124` in an unpadded one; new logs start at `D001`).
3. `decided_by`: `human` when the user decided, `agent-accepted` when you proposed and
   the user accepted, `agent` only for calls the user delegated. If
   `.claude/decision-log.json` lists people, use their names as the reference describes.
4. Write only after the user confirms. Append new rows at the bottom; the only in-place
   edits allowed are the old row's `status`, wording fixes, `notes_editable`, and
   approving a `proposed` row unchanged (the reference's Rule 6).
5. Run the checker and fix anything it reports before moving on.

## Step 3: Look up decisions

- "What did we decide about X?" → run `--current` and answer from it.
- Open questions and proposed decisions awaiting approval → run `--open` (proposed rows
  are marked `(proposed)`). Resolve them by the reference's Rule 6.
- Open a row's `source` only when the user needs the reasoning.
- Never read the whole log into context when a view answers the question.

## Step 4: Update notes

`notes_editable` holds follow-ups and qualifiers. Change or clear it whenever the user
asks or a follow-up is done; no new row is needed. A follow-up that becomes a decision
gets its own row (Step 2).

## Step 5: Convert an existing log

Follow "Conversion" in the reference exactly. In short:

1. Never edit the original. Write `<name>.converted.tsv` and
   `<name>.conversion-report.md` next to it.
2. Never renumber an ID.
3. List everything you were unsure about first in the report.
4. Run the checker on the converted file; it must exit 0.
5. Then have it independently reviewed (a fresh subagent where available, otherwise a
   separate pass that re-reads the files), as the reference's "Independent review"
   describes: standing parts of superseded rows, links hidden in prose, and nothing lost.
   Fix what it finds, re-run the checker, and add the findings to the report before you
   ask for approval.
6. After the user approves, adopt it as the reference describes; the user commits in
   GitHub Desktop.
