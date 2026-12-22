# Decision Log Schema

The format every decision log follows, and how existing logs are converted into it.
The checker (`scripts/check_decision_log.py`) enforces everything marked "checked".

## File

- Path: the `Decision log` line in `CLAUDE.md`. Kit default: `docs/decisions.tsv`
  (`single`) or `<subproject>/docs/decisions.tsv` (`multi-subproject`); one log per
  subproject.
- UTF-8 without BOM, tab-separated, one header row, one decision per row. (checked)
- Cells contain no tabs or newlines. No quoting: a `"` is an ordinary character.
- LF or CRLF line endings, but not both in one file. (checked)
- **In format** means the header has all 12 columns below; "optional" means the cell may
  be empty, not that the column may be missing. A log lacking any column is reported as
  not in format (checker exit 3) and must be converted, never patched in place. (checked)

## Columns

Tools read columns **by header name**. The order below is the convention for new logs
and for people reading the file. A repo may add its own extra columns; tools leave them
alone and the checker lists them in its summary.

| column | required | content |
| --- | --- | --- |
| `id` | yes | `D` + digits. New logs use three digits (`D001`). Existing IDs are never renumbered (`D76` stays `D76`). Unique. (checked) |
| `date` | yes | `YYYY-MM-DD` the row was written. (checked) |
| `area` | yes | Short free-text topic chosen by the repo (`master`, `exports`, …). |
| `decision` | yes | What is decided, readable on its own. Over 600 characters warns: move reasoning to `source`. |
| `reason` | yes | Why, in one or two sentences. |
| `cost_if_wrong` | no | What breaks, or what it costs, if this turns out wrong. |
| `decided_by` | yes | `human`, `agent-accepted` (Claude proposed, a person accepted), `agent` (Claude decided within delegated authority), or custom names (below). (checked) |
| `status` | yes | `open`, `proposed`, `decided`, `superseded`, `withdrawn`. (checked) |
| `supersedes` | no | IDs this row replaces, space-separated. (checked) |
| `related` | no | IDs this row cites without changing them, space-separated. (checked) |
| `notes_editable` | no | Follow-ups and qualifiers ("curator to inspect example results", "current setup"). Anyone may edit or clear it at any time. |
| `source` | no | Where the full reasoning is: `docs/…-design.md#d5`, a ruling, or `conversation YYYY-MM-DD`. |

### Custom names (opt-in)

A repo that wants its own people or roles lists them in `.claude/decision-log.json`:

```json
{"people": ["curator", "spec-manager"]}
```

The file is project-owned (`/sync-workflow` never writes it). The checker finds it by
walking up from the log to the repo root. When present, `decided_by` may also be a listed
name (in place of `human`) or `agent-accepted:<name>` (who accepted Claude's proposal).

### Status meanings

- `open` — a question recorded but not decided; the row states the question and options.
- `proposed` — an answer drafted and waiting for approval; the row states the decision as
  it would stand. `decided_by` here means who drafted it (usually `agent`) until approval.
  Its `supersedes` names what it would replace; those rows stay in force (`decided`)
  until it is approved.
- `decided` — in force.
- `superseded` — replaced by a later row whose `supersedes` names this ID.
- `withdrawn` — dropped, or a proposal that never took effect as written; explain why in
  `notes_editable`, `source` or a new row.

**A row's status decides whether its `supersedes` is in effect** (checked):

| status of the row | its `supersedes` | rows it names must be |
| --- | --- | --- |
| `decided`, `superseded` | in effect (or was) | `superseded` |
| `proposed` | pending approval | still in force, unless another row supersedes them |
| `withdrawn` | no longer in effect, kept as a record | either (a dropped replacement does not restore what it replaced) |

## Rules

1. **Append, don't rewrite.** New rows go at the bottom with the next ID.
2. **Restate and supersede.** A change in substance (narrowed, extended, partly reversed)
   gets a new row stating the *whole* current decision, with the old ID in `supersedes`.
   The only edit to the old row is `status: superseded`. Partial supersession too: the
   new row restates the part that still stands.
3. **In-place edits only for wording** that does not change meaning. Exception:
   `notes_editable` may change freely.
4. **Confirm before writing.** Show the exact rows; write after the user agrees.
5. **Run the checker after every write.**
6. **Resolving `proposed` and `open` rows** (the in-place edits are an exception to Rule 3).
   - **Approved as written:** edit the `proposed` row in place: `status` → `decided`;
     `decided_by` → who approved (`agent-accepted`, `human`, or a custom name); the
     approval date in `notes_editable`. Every row it names in `supersedes` → `superseded`.
   - **Approved with changes:** the proposal → `withdrawn` (it never took effect as
     written), with "approved with changes as Dnnn" in `notes_editable`. A new row states
     the decision as approved; its `supersedes` names every row it actually replaces, and
     its `related` names the proposal. It restates whatever still stands (Rule 2).
   - **Rejected:** the proposal → `withdrawn`; its `supersedes` stays as a record, and the
     rows it named stay in force.
   - **An `open` question answered:** a new row with the answer that supersedes the open
     row (and anything else it replaces). A question dropped → `withdrawn`.
   Keep proposals in the log, not in a separate file, so their IDs never collide.

Checked link rules: every `supersedes`/`related` ID exists; a row named by a `decided`
or `superseded` row's `supersedes` is `superseded`, and a `superseded` row is named by
one of those (or by a `withdrawn` row's); no row supersedes itself, a higher or equal ID, or a
later-dated row; no cycles.

## Cross-log citations

IDs are unique only within one log. To cite a decision in another subproject's log, use
`<prefix>:<id>`, e.g. `master_schema_script:D017`. The prefix is the subproject folder
name, or the repo name for a root-level log. Prefixed IDs are allowed in `related` (the
checker warns "not verified") and never in `supersedes`.

## Example

```tsv
id	date	area	decision	reason	cost_if_wrong	decided_by	status	supersedes	related	notes_editable	source
D001	2026-11-16	refresh	Exclude release-ignore-errors templates and drafts from refresh.	Not for automated curation.		human	superseded				foundation design §6
D002	2026-11-28	refresh	Exclude release-ignore-errors templates from refresh; drafts are refreshed in report-only mode.	Drafts need the same QC as releases without reaching the master.	A report-only bug could let drafts in.	agent-accepted	decided	D001			conversation 2026-11-28
D003	2026-12-01	menus	Open: combine or split the gene symbol menus in the master?	Templates use gene_symbol_* for viral and bacterial genes.		human	open		D002	revisit after node review	
```

## Conversion

Conversion is a reviewed proposal. Nothing is replaced until the user approves.

### Outputs, next to the original

- `<name>.converted.tsv` — the log in this format (for a markdown source, name it after
  the target path in `CLAUDE.md`, e.g. `decisions.converted.tsv`).
- `<name>.conversion-report.md` — every change, using the report template below.

The checker must exit 0 on the converted file, and the independent review below must be
done, before you ask for review.

### Independent review (before asking for approval)

The checker cannot see a standing rule that was dropped or a supersession written only in
prose, and the person who converted the log tends to confirm their own reading. So, after
the checker exits 0, have the conversion reviewed by a fresh reviewer: a subagent given
only the original, the converted file, the report and this reference; where no subagent
is available, a separate pass that re-reads those files instead of relying on memory of
the conversion. It checks at least:

1. **Standing parts.** For every row that is `superseded` in the converted file, quote
   side by side what still stood of it and the current row that restates it, or say why
   nothing stands. A claim that a later row restates it must be shown, not assumed.
2. **Links in prose.** Search every text cell and status in the original for
   "supersede", "replace", "amend", "override", "instead of", "see D…", "per D…" and
   similar. Each hit is either a link in `supersedes`/`related` or listed under Unsure.
3. **Nothing lost.** Every kept cell is byte-identical to the original (compare with a
   script, not by eye); encoding, quoting and line endings are as the schema requires.

Fix what it finds, run the checker again, and list its findings and what you did about
them under `## Independent review` in the report.

### From a TSV log

- Keep every ID, date, area, decision, reason, cost_if_wrong and source exactly.
  Columns are matched by header name.
- `status`:
  - `decided…` and `implemented` → `decided`
  - `open` → `open`
  - `proposed`, `draft`, `pending approval` and the like → `proposed`. Rows kept in a
    separate drafts file are merged into the converted log as `proposed` (keep their
    IDs; list each under Unsure).
  - `superseded by Dxxx` → `superseded`, and add this ID to `Dxxx`'s `supersedes`
  - Anything after the base value (`decided; curator to inspect example results`,
    `decided (current setup)`, `decided; extended 2026-11-30 (…)`) moves to
    `notes_editable`.
- `decided_by`:
  - a person or role (`curator`) → `human`, unless the user opts in to custom names
    during review (then keep the name and propose `.claude/decision-log.json`)
  - `Claude, accepted by <name>` → `agent-accepted` (or `agent-accepted:<name>`)
  - `Claude (ruling)`, `Claude (finding)`, `Claude` → `agent`
- **Partial supersession** (`superseded by D062 (drafts); release-ignore-errors part
  stands`): mark the old row `superseded`; add a new row with the next ID, dated the
  conversion date, that restates the part that stands and lists the old ID in
  `supersedes`; `decided_by` `human` once approved; `source`
  `conversion YYYY-MM-DD`.
- **Empty required cells** (often `reason`): fill with a one-sentence summary drawn from
  `source` if you can, otherwise ask; list every one under Unsure.

### From decisions in a markdown design doc

- One row per decision ID, keeping the ID as written.
- A normal `**Dn. …**` section: `decision` = the bold statement; `reason` = a one- or
  two-sentence summary of the section; `source` = `<doc path>#dn`; `date` = the section's
  own date if stated, else the doc's date (list every inferred date under Unsure).
- A section covering several IDs (`**D11–D13 (…)**`): still one row per ID. Split the
  statement per ID where the section itemizes it; otherwise the rows share the section's
  statement and the section goes under Unsure.
- "Superseded by Dy" / "Superseded in timing by Dy": apply the partial-supersession rule
  if part still stands, otherwise mark superseded and fill `Dy`'s `supersedes`.
- "Amends Dx" / "Amended … by Dy" where the original section was rewritten in place: the
  row keeps the section's current text; the amending decision gets the other ID in
  `related`. List each case under Unsure so the user can turn it into a
  restate-and-supersede instead.
- Do not edit the design doc. After adoption, offer once to add a line at its top saying
  new decisions go in the TSV.

### Adoption (after the user approves)

1. Replace the original with the converted file (for markdown, write it to the
   `CLAUDE.md` path).
2. Update `CLAUDE.md`'s `Decision log` line if the path changed.
3. Keep or delete the report, as the user chooses.
4. Run the checker: exit 0.
5. The user commits in GitHub Desktop (type `docs`).

### Report template

```markdown
# Conversion report: <original path>

Converted <date>. Rows: <n original> → <n converted> (<k> new restating rows).

## Unsure (review first)
- <ID>: <what is uncertain and what you chose>

## Independent review
- Reviewer: <subagent | separate pass>
- <finding>: <what changed, or why nothing did>

## Status mappings
| id | old status | new status | moved to notes_editable |

## decided_by mappings
| old value | new value | rows |

## Links moved from prose
| id | prose | column | value |

## New restating rows
| new id | supersedes | restated part |

## Cells shortened
| id | column | where the full text now lives |
```
