# Restructuring Plan and Roadmap Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn the approved design into committed planning documents (revised `plan.md`, new `roadmap.md` and `roadmap-issues.tsv`, revised `todo.md`, proposed decision rows, and small `CLAUDE.md`, `dev/README.md` and `HANDOFF.md` updates) without losing any item from the meeting, issue #139 or the existing plan.

**Architecture:** Documentation only; no ontology, template, ODK config or external import file changes. Two throwaway checkers in the session scratchpad act as the tests: one checks that required content is present and forbidden content absent across the documents, the other validates the issue table. Every content task first adds its expectations to the checker (fails), then writes the document (passes).

**Tech Stack:** Markdown, TSV, Python 3 (standard library only) for the checkers, the decision-log skill's checker.

**Spec:** `dev/superpowers/specs/2026-12-22-restructuring-roadmap-design.md` (approved 2026-12-22). Executors read both. The spec carries the content; this plan says where it goes and how it is checked.

## Global Constraints

- Internal documents only under `dev/`; nothing in `docs/`; no new links to the GitHub Pages site outside `dev/` (D006, D007).
- Claude never runs `git commit` or `git push` (D009). Every "Commit" step below means: stop, list the changed files, and leave committing to the human in GitHub Desktop; the commit message is drafted at `/wrap-up`.
- Sanitized content only (D011): no personal or off-topic material from the meeting. People are named only where project-relevant, and never as assignees.
- Everything written is **proposed** pending harmonization with Charlie's roadmap; documents say so near the top.
- Reserved terms: "slot" means only a LinkML schema slot; an entry in `genepio-odk.yaml` is a "component entry" or "external import entry"; "import" is always qualified as **external import** (`src/ontology/imports/`) or **internal import** (a component in `src/ontology/components/`).
- Work streams are numbered 1–7 as in the spec: 1 Curation workbooks and templates, 2 Orphaned and stale files, 3 SSSOM component, 4 External import management, 5 Geographical component setup, 6 Information resources, 7 Foundation review.
- Branch names: `{user}-restructure-ws<N>-<topic>` (team wiki "Branch & Commit Tags").
- Issue references use the numbers in the spec; issues whose numbers were not captured are written "number to be identified", never guessed.
- Decision rows: 12 columns, tab-separated, `decision` under 600 characters, checker must pass with 0 errors.
- Text in the session scratchpad is throwaway and never committed. Scratchpad: `C:\Users\cmrnr\AppData\Local\Temp\claude\s\136123805265\scratchpad`.

## Review Focus

1. **Silent loss from the old `plan.md`/`todo.md`.** A reader of the old plan expects every file name, URL, count and rationale to survive. Pinned by Task 1's `old_tokens` checks (every backticked token and URL in `git show HEAD:dev/restructure/plan.md` and `todo.md` must appear in the new versions).
2. **Cross-document disagreement** (a stream, issue or dependency in one file but not another). Pinned by Task 5's validator checks that every stream parent and every issue number in `roadmap-issues.tsv` appears in `roadmap.md`, and every stream heading appears in `plan.md` and `todo.md`.
3. **Personal or off-topic content leaking in.** Pinned by Task 1's `forbidden` list, checked over every file this plan writes.
4. **Proposals read as decisions or mentions read as assignments.** Pinned by Task 1's required "proposed" status line in each document, Task 5's "no assignee column" rule, and Task 2's `status=proposed` check on D012–D020.
5. **Stale stream numbers** ("Work Stream 5" meaning the review, "WS8", "1–8"). Pinned by Task 1's `forbidden` patterns for the new files and the D008–D010 note check in Task 2.

---

### Task 1: Coverage checker

**Files:**
- Create: `<scratchpad>/check_docs.py`

**Interfaces:**
- Produces: `python <scratchpad>/check_docs.py <repo_root>` exits 0 when all checks pass, 1 otherwise, printing one line per failure as `FAIL <file>: <reason>`. Later tasks add entries to the module-level `REQUIRED: dict[str, list[str]]` (file path relative to repo root → substrings that must appear) and rely on the built-in checks below.

- [ ] **Step 1: Write the checker with these checks**
  - `REQUIRED`: initially empty dict; each later task adds its own entries. Matching is case-insensitive substring matching.
  - `old_tokens`: for `dev/restructure/plan.md` and `dev/restructure/todo.md`, read the committed version with `git -C <repo_root> show HEAD:<path>`, extract every backticked span (regex `` `([^`]+)` ``) and every `https?://\S+` URL (strip trailing `)` `.` `,`), and require each to appear in the new file at the same path **or** in `dev/restructure/roadmap.md`.
  - `forbidden` (case-insensitive, whole-word, over `dev/restructure/plan.md`, `roadmap.md`, `todo.md`, `roadmap-issues.tsv`): a list of personal and off-topic terms from the meeting, kept only in the scratchpad checker, plus `component slot`, `WS8`, `Work Stream 8`, `Work Streams 1–8`, `assignee`.
  - `proposed_banner`: each of `plan.md`, `roadmap.md`, `todo.md` contains the phrase `proposed` within its first 15 lines.
  - Missing files count as failures, not crashes.

- [ ] **Step 2: Run it to verify it fails**

Run: `python <scratchpad>/check_docs.py C:/Users/cmrnr/Documents/GitHub/genepio`
Expected: exit 1; `FAIL` lines for the missing `roadmap.md`, for the missing proposed banners, and for `old_tokens` only where tokens are absent (the old files are still in place, so most `old_tokens` pass).

- [ ] **Step 3: Commit** — nothing to commit (scratchpad only).

---

### Task 2: Decision rows

**Files:**
- Modify: `dev/restructure/decisions.tsv` (append D012–D020; edit `notes_editable` of D008, D009, D010)

**Interfaces:**
- Consumes: nothing.
- Produces: decision IDs D012–D020 that Tasks 3–6 cite exactly as listed here.

- [ ] **Step 1: Add to `REQUIRED` in `check_docs.py`**
  - `dev/restructure/decisions.tsv`: `D012`, `D013`, `D014`, `D015`, `D016`, `D017`, `D018`, `D019`, `D020`, `now Work Stream 7`.

- [ ] **Step 2: Run both checks to verify they fail**

Run: `python <scratchpad>/check_docs.py C:/Users/cmrnr/Documents/GitHub/genepio`
Expected: `FAIL dev/restructure/decisions.tsv` lines for D012–D020 and the renumbering note.

- [ ] **Step 3: Write the rows** with Python's `csv` module (`delimiter='\t'`, `lineterminator='\n'`, UTF-8, append mode; never hand-type tabs). Every new row: `date` `2026-12-22`, `decided_by` `agent`, `status` `proposed`, `supersedes` empty, `notes_editable` `Drafted from Rhiannon's decisions in the 2026-12-22 session; awaiting harmonization with Charlie's roadmap`, `source` `dev/superpowers/specs/2026-12-22-restructuring-roadmap-design.md; conversation 2026-12-22 (planning meeting, transcript not committed)`.

| id | area | decision | reason | cost_if_wrong | related |
|---|---|---|---|---|---|
| D012 | workflow | The restructuring (phase 1) includes an item only if it is needed for the pipeline to work end to end: Google Sheets ROBOT template tabs, TSV files, components, passing build, with every source file in a known, working home and accurately described. Components whose content comes later (geographical, specification annotations, SSSOM) get their structure built and tested with proof-of-concept rows; filling content is a later phase. Anything that improves curation or adds capability is phase 2 or 3 | Keeps the restructuring finite; without a test every idea from the meeting and #139 would be pulled in | Too narrow: later phases hit untested structure and stall on debugging. Too wide: the restructuring never finishes | D003 |
| D013 | workflow | A restructuring branch may not merge if it loses published content. An automated Published Content Preservation Check compares the branch build with the root genepio.owl on master: every GENEPIO term must still be present or formally deprecated, with its labels, definitions, mentions axioms, cross-references and other annotations and axioms intact. Additions are allowed; intended changes or removals must be listed in the pull request. The same rule applies when the old curation workbook is archived | Published terms are searchable and in use, and the restructuring moves rows between templates and components, where silent loss is easy | Lost terms or content break users' data and searches and are found only after release | D012 |
| D014 | templates | Restructuring templates target new standardized curation workbooks in the shared curation drive (one per category: temp, spec, SSSOM, branch; tabs named {category}_{name}), built from the structure in src/templates/README.md. The GENEPIO_ROBOT Tables workbook stays unchanged until every template target has switched, and is archived only after a check confirms no data loss (D013) | The old workbook mixes many tab types and history; standardized workbooks make each tab match its template | Archiving too early loses curated rows; switching piecemeal leaves two sources of truth | D004 D013 |
| D015 | workflow | The restructuring has seven work streams, numbered in rough order of work: 1 curation workbooks and templates, 2 orphaned and stale files, 3 SSSOM component, 4 external import management, 5 geographical component setup, 6 information resources, 7 foundation review (formerly Work Stream 5). Likely one branch per stream ({user}-restructure-ws<N>-<topic>), sub-branches allowed; streams are unassigned until picked up. Planning lives in dev/restructure/plan.md, roadmap.md and roadmap-issues.tsv | Workbooks and templates are too interwoven to split; new streams cover #139 items; numbers in order are easier to follow | Overlapping streams cause merge conflicts or a pipeline that works on no single branch | D003 D004 D006 |
| D016 | workflow | Roadmap: phase 1 restructuring (Work Streams 1–7), phase 2 protocols (written from real use, detailed and quick-reference versions, contributing guide, routine audits), phase 3 streamlining. GitHub structure: one milestone per phase (plus possibly Later), a restructuring parent issue (#139 or a replacement) with one parent issue per stream and tasks as sub-issues, blocked-by links for order, and a GenEpiO GitHub Project if permissions allow | Makes the plan presentable at the team roadmapping session and lets work be handed off with visible blockers | Milestones that do not match the team's view mean reorganizing issues later | D015 |
| D017 | workflow | Work Stream 7 (formerly Work Stream 5) is a one-time foundation review that closes the restructuring: component placement, main-file extraction, documentation channels (D008), the AI-use policy (D010), README accuracy and issue triage. It is run as a repeatable checklist so that routine team audits every 3–6 months after the restructuring can follow it; outcomes are logged even when nothing changes | A checkpoint stops the restructuring drifting, and a repeatable audit keeps the structure from slipping afterwards | Misplaced terms and stale documents accumulate unnoticed | D008 D010 D016 |
| D018 | imports | During the restructuring, external imports stay OntoFox-managed; Work Stream 4 splits ENVO and MONDO out of general_ontofox.txt and adds NCBO. Converting OntoFox external imports to ODK-managed ones without losing intermediate classes, external import file clean-up (#125) and OWL to OFN (#101) are phase 3, to be planned with Damion | A one-to-one conversion would lose intermediate classes the branches need, so it needs careful design | Converting early drops classes from published branches | D015 |
| D019 | sssom | In the restructuring the SSSOM component (sssom.ofn from robot_sssom.tsv) covers base mappings including term replaced by, replacement mappings for terms that cannot be formally deprecated, and the deprecation-linkage overlay for externally imported terms (#103), tested with one proof-of-concept row per annotation type; Work Stream 3 also decides on dcterms:replaces (#126). Managing all synonymy in SSSOM (#84) is phase 3 | Gets the agreed mapping cases working without the large spillover of synonymy management | Too little and users holding old IRIs cannot find replacements; too much and the stream stalls | D015 |
| D020 | workflow | Reserved terms in project text and Claude output: "slot" means only a LinkML schema slot; an entry in genepio-odk.yaml is a "component entry" or "external import entry". "Import" is always qualified: an external import is an external ontology module (src/ontology/imports/); an internal import is a GENEPIO component (src/ontology/components/) imported into genepio-edit.ofn | The same words mean different things in specification work and in ODK, which confused discussion | Ambiguous documents and instructions | (empty) |

  Then set `notes_editable` in place (allowed by the schema at any time):
  - D008: `Work Stream 5 item (now Work Stream 7, foundation review; renumbered 2026-12-22, D015)`
  - D009: `Review when the AI-use policy is decided (D010, Work Stream 5; now Work Stream 7, renumbered 2026-12-22, D015). Does not bind commits made without Claude`
  - D010: `Work Stream 5 item (now Work Stream 7, foundation review; renumbered 2026-12-22, D015)`

- [ ] **Step 4: Run checks to verify they pass**

Run: `python .claude/skills/decision-log/scripts/check_decision_log.py dev/restructure/decisions.tsv`
Expected: `20 rows: open 2, proposed 9, decided 8, superseded 1, withdrawn 0; latest D020; 0 errors, 0 warnings`

Run: `python .claude/skills/decision-log/scripts/check_decision_log.py dev/restructure/decisions.tsv --open`
Expected: D008, D010 open and D012–D020 marked `(proposed)`.

Run: `python <scratchpad>/check_docs.py C:/Users/cmrnr/Documents/GitHub/genepio`
Expected: no `FAIL dev/restructure/decisions.tsv` lines.

- [ ] **Step 5: Commit** — stop; changed file: `dev/restructure/decisions.tsv`.

---

### Task 3: Restructuring plan (`plan.md`)

**Files:**
- Modify (rewrite): `dev/restructure/plan.md`

**Interfaces:**
- Consumes: D012–D020 (Task 2).
- Produces: stream headings exactly `## Work Stream <N> — <name>` with the seven names in Global Constraints; Tasks 4–5 match these names.

- [ ] **Step 1: Add to `REQUIRED`** for `dev/restructure/plan.md`: the seven exact headings; `Foundational test`; `Published Content Preservation Check`; `` genepio.owl` on `master ``; `No loss`; `Order`; `{user}-restructure-ws`; `#142`; `#144`; `#103`; `#126`; `purl.obolibrary.org/obo/genepio/imports/`; `robot_spec_merge.tsv`; `robot_spec_annotations.tsv`; `robot_temp_obi.tsv`; `robot_temp_envo.tsv`; `robot_temp_general.tsv`; `planned_obsolescence.ofn`; `geographical.ofn`; `robot_sssom_geoname.tsv`; `robot_sssom_wikidata.tsv`; `gazetteer.ofn`; `212`; `47`; `NCBO`; `OntoFox`; `Mermaid`; `dev/pipeline/pipeline.yaml`; `unverified`; `source: human`; `release scope`; `count`; `CI check`; `D008`; `D010`; `Assisted-by`; `aquilax.ai`; `Old numbering`; `roadmap.md`; `D012`–`D020` each.

- [ ] **Step 2: Run the checker to verify it fails** (Expected: `FAIL dev/restructure/plan.md` lines for the new headings and terms).

- [ ] **Step 3: Write `plan.md`** in this section order, content taken from the spec's sections of the same names:
  1. Title, one-line status (`Status: proposed, pending harmonization with Charlie's roadmap; see decisions D012–D020`), and a short intro (ODK v1.6.1, templates + components, links to `roadmap.md`, `todo.md`, `roadmap-issues.tsv`, `decisions.tsv`).
  2. `## Principles`: the foundational test (D012), structure without content, no loss of published content (D013), workbooks (D014), pipeline operational at the end of each stream and no tiny branches (Inventory M-01, M-02), working directly in a template versus a separate working document case by case with curation status making clear it is not a release (M-13), no assignments (people and existing work are notes), reserved terms (D020).
  3. `## Published Content Preservation Check`: the spec's guardrail paragraph.
  4. `## Old numbering`: the old-to-new mapping table and the D008–D010 note.
  5. `## Work Stream 1` … `## Work Stream 7`: the spec's stream sections, each ending with `**Branch:** {user}-restructure-ws<N>-<topic>` (topics: `workbooks-templates`, `orphans`, `sssom`, `external-imports`, `geographical`, `info-resources`, `foundation-review`) and `**Why:**` carried over from the old plan where one existed. Work Stream 7 keeps the old Work Stream 5 text verbatim for documentation channels and the AI-use policy (all four channels, the Pages site facts, the five-point policy, the four questions, the AquilaX citation and URL). Work Stream 6 carries the spec's full "Pipeline manifest and diagrams" bullet (manifest fields, evidence sources, human review, external entity candidates, three views and colours, facts to verify, regeneration script and CI check, timing).
  6. `## Order`: the spec's order table and the two bullets.

- [ ] **Step 4: Run the checker to verify it passes** (Expected: no `FAIL dev/restructure/plan.md` lines; `old_tokens` for `plan.md` pass).

- [ ] **Step 5: Commit** — stop; changed file: `dev/restructure/plan.md`.

---

### Task 4: Roadmap (`roadmap.md`)

**Files:**
- Create: `dev/restructure/roadmap.md`

**Interfaces:**
- Consumes: stream names (Task 3), D016.
- Produces: the issue numbers and keys that Task 5's table must match; every existing issue number appears as `#<n>`.

- [ ] **Step 1: Add to `REQUIRED`** for `dev/restructure/roadmap.md`: `Phase 1`, `Phase 2`, `Phase 3`, `Later`, `#139`, `#167`, `#146`, `#144`, `#142`, `#140`, `#131`, `#126`, `#125`, `#114`, `#104`, `#103`, `#101`, `#84`, `IAO:0000002`, `quick-reference`, `relevant file structure`, `contributing`, `routine team audits`, `Anoosha`, `controlled data entry`, `OntoFox`, `intermediate classes`, `NCIT`, `rdf:type`, `instance audit`, `number to be identified`, `manuscript`, `knowledge graph`, `GitHub Project`, `blocked by`, `sub-issue`, `roadmap-issues.tsv`, `harmoniz`.

- [ ] **Step 2: Run the checker to verify it fails.**

- [ ] **Step 3: Write `roadmap.md`** in this order, from the spec's "The roadmap" and "GitHub structure (proposed)" sections:
  1. Title, status line (proposed; to be harmonized with Charlie's roadmap, then presented at the team roadmapping session), and how it relates to `plan.md` and `roadmap-issues.tsv`.
  2. `## Phase 1 — Restructuring`: one line per Work Stream 1–7 pointing to `plan.md`.
  3. `## Phase 2 — Protocols`, `## Phase 3 — Streamlining`, `## Later and ongoing issue work`: every bullet from the spec, each existing issue as `#<n>`; where placement between phase 2, phase 3 and Later is left open, choose one and mark it `(placement proposed)`.
  4. `## Outside this roadmap`: manuscript, knowledge graphs, polished diagrams, import checker.
  5. `## GitHub structure (proposed)`: the spec's bullets, including the sub-issue versus blocked-by meanings, Charlie's call on #139 (add comments rather than edit the original), per-person assignment issues later, the GenEpiO Project, and the process note that future planning transcripts can be mined for milestones (M-31).
  6. `## Issues reviewed in the 2026-12-22 meeting`: a table `issue | title | where it goes`, covering every issue in the spec's Inventory "Issues reviewed" line, with `#139`'s reversed task flagged (should read OWL → OFN, #101) and `#101`/`#125` marked as overlapping.

- [ ] **Step 4: Run the checker to verify it passes.**

- [ ] **Step 5: Commit** — stop; changed file: `dev/restructure/roadmap.md`.

---

### Task 5: Issue table and validator

**Files:**
- Create: `dev/restructure/roadmap-issues.tsv`
- Create: `<scratchpad>/check_issues.py`

**Interfaces:**
- Consumes: `roadmap.md` (Task 4), `plan.md` headings (Task 3), `todo.md` is checked later in Task 6.
- Produces: `python <scratchpad>/check_issues.py <repo_root>` exits 0 when valid; prints `FAIL <reason>` lines otherwise.

- [ ] **Step 1: Write `check_issues.py`** with these rules:
  - Header exactly `key	kind	title	milestone	parent	blocked_by	github_issue	action	branch	notes`; every row has 10 fields.
  - `key` unique; `kind` ∈ {`milestone`, `parent`, `task`, `existing`}; `action` ∈ {`create`, `link`, `close-duplicate`, `fix-text`, `none`}.
  - `milestone` empty only for milestone rows and otherwise names a milestone row; `parent` and every `blocked_by` key name existing rows; no row is its own ancestor.
  - Milestone rows `M1`, `M2`, `M3` exist (titles containing `Phase 1`, `Phase 2`, `Phase 3`); `ML` (Later) optional.
  - Parent rows `WS1`–`WS7` exist, each with `milestone` `M1`, `branch` matching `^\{user\}-restructure-ws<N>-[a-z-]+$` for its own N, and a title containing its stream name from Global Constraints.
  - `github_issue` is empty or `#<digits>`; `existing` rows with `action` `link` and empty `github_issue` must have `number to be identified` in `notes`.
  - Every `#<n>` in `roadmap.md` appears in some row's `github_issue`, and every `github_issue` appears in `roadmap.md`.
  - Every `WS<N>` stream name appears as a heading in `plan.md`.
  - `WS1` is the `blocked_by` of `WS5` and of the SSSOM tab task under `WS3`; `WS2`'s `term_mapping.owl` review task is the `blocked_by` of the WS3 content migration task; `WS7` is blocked by `WS1`–`WS6`; the Published Content Preservation Check task `X01` is in the `blocked_by` of each `WS<N>.merge` row for N = 1–5.
  - No column named or containing `assignee`.

- [ ] **Step 2: Run it to verify it fails** (Expected: `FAIL` because the TSV does not exist).

- [ ] **Step 3: Write `roadmap-issues.tsv`** with Python's `csv` module (tab delimiter, `\n` endings, UTF-8). Rows:
  - Milestones `M1` (Phase 1 — Restructuring), `M2` (Phase 2 — Protocols), `M3` (Phase 3 — Streamlining), `ML` (Later).
  - `R0`: kind `existing`, title from #139, `github_issue` `#139`, action `link`, notes: "Restructuring parent issue, or replaced by a new one: Charlie's call; add comments rather than edit the original". Plus `R0a`: kind `existing`, `#139`, action `fix-text`, notes: "Last task reads 'Convert external imports from ofn to owl'; should read OWL to OFN (#101)".
  - `X01`: task, parent `R0`, milestone `M1`, "Build the Published Content Preservation Check (D013)".
  - `WS1`–`WS7`: parent rows, parent `R0`, with branches from Task 3.
  - Under each `WS<N>`: one `task` row per checklist item that Task 6 writes into `todo.md` for that stream (keys `WS<N>.<k>`), plus one `WS<N>.merge` task "Merge Work Stream <N>" blocked by `X01` for N = 1–5.
  - Existing issues under their stream or phase: `#142` and `#144` → WS2 (`link`); `#103` and `#126` → WS3 (`link`); `#146` → M2; contributing guidance (number to be identified) → M2; `#114` → ML; `#84`, `#125` → M3 (`link`); `#101` → M3, action `close-duplicate`, notes "overlaps #125; merge or close with a pointer"; `#167`, `#140`, `#131`, `#104` → the milestone chosen in `roadmap.md`; NCIT review parent → `create` under the milestone chosen in `roadmap.md`; instance audit and `rdf:type` annotation issue → `link`, "number to be identified".
  - Notes may mention people (for example "SSSOM conversion of term_mapping.owl already in the shared drive, see #142"), never as owners.

- [ ] **Step 4: Run the validator to verify it passes.** (The `todo.md` cross-check is added in Task 6, so it is not part of this run.)

Run: `python <scratchpad>/check_issues.py C:/Users/cmrnr/Documents/GitHub/genepio`
Expected: exit 0, no `FAIL` lines.

- [ ] **Step 5: Commit** — stop; changed file: `dev/restructure/roadmap-issues.tsv`.

---

### Task 6: To-do list, CLAUDE.md, dev README and handoff

**Files:**
- Modify (rewrite): `dev/restructure/todo.md`
- Modify: `CLAUDE.md` (Workflow conventions section; `src/ontology/components/*.ofn` description in Repository Architecture)
- Modify: `dev/README.md` (`restructure/` row; "Documentation channels" paragraph)
- Modify: `dev/HANDOFF.md`

**Interfaces:**
- Consumes: stream headings (Task 3), table keys (Task 5).
- Produces: `todo.md` checklist items that correspond one-to-one with the `WS<N>.<k>` task rows of `roadmap-issues.tsv`.

- [ ] **Step 1: Add checks.**
  - `REQUIRED` for `dev/restructure/todo.md`: the seven stream headings, `Cross-cutting`, `Published Content Preservation Check`, `proposed`.
  - `REQUIRED` for `CLAUDE.md`: `Reserved terms`, `component entry`, `external import entry`, `external import`, `internal import`.
  - `REQUIRED` for `dev/README.md`: `roadmap.md`, `roadmap-issues.tsv`, `Work Stream 7`.
  - `forbidden` additions for `CLAUDE.md`: `specification_field.ofn`, `specification_enum.ofn`, `specification_mint.ofn`, `temporary_mint.ofn` (the non-existent component files).
  - In `check_issues.py`: the count of `- [ ]` items under each `## Work Stream <N>` heading in `todo.md` equals the number of `WS<N>.<k>` task rows (excluding `WS<N>.merge`), and each item's text equals that row's `title`.

- [ ] **Step 2: Run both checkers to verify they fail.**

- [ ] **Step 3: Write the files.**
  - `todo.md`: status line (proposed), a `## Cross-cutting` section (build the Published Content Preservation Check; harmonize with Charlie's roadmap; create GitHub milestones and issues from `roadmap-issues.tsv` after harmonization), then one `## Work Stream <N> — <name>` checklist per stream. Every old `todo.md` item survives under its new stream (old WS5 items under Work Stream 7). Item text equals the matching table row titles.
  - `CLAUDE.md`: add a `- **Reserved terms:**` bullet to "Workflow conventions" with the D020 wording; correct the `components/*.ofn` bullet so it lists the real component files (`deprecation.ofn`, `gazetteer.ofn`, `gaz_insdc_mapping.ofn`, `hardcoded.ofn`, `specification.owl`) and says the `specification*.tsv` and `temporary_mint.tsv` templates in `src/templates/` build `specification.owl`. Change no other rules.
  - `dev/README.md`: the `restructure/` row lists `plan.md` (the seven work streams and why), `roadmap.md`, `roadmap-issues.tsv`, `todo.md`, `decisions.tsv`; the documentation-channels paragraph says "D008, Work Stream 7 in `restructure/plan.md`".
  - `dev/HANDOFF.md`: active design and plan point to the 2026-12-22 roadmap spec and this plan; current stage "Restructuring plan and roadmap written (proposed); harmonize with Charlie's roadmap next"; Next Actions: 1. harmonize with Charlie's roadmap, then mark D012–D020 decided or revise; 2. open the foundation PR; 3. create milestones and issues from `roadmap-issues.tsv`; decision log line updated to latest D020, open 2, proposed 9. Keep under ~80 lines.

- [ ] **Step 4: Run both checkers to verify they pass** (exit 0 each), and the decision-log checker (0 errors).

- [ ] **Step 5: Commit** — stop; changed files: `dev/restructure/todo.md`, `CLAUDE.md`, `dev/README.md`, `dev/HANDOFF.md`.

---

### Task 7: Final coverage walk

**Files:**
- Read only: the spec, all files written above.

- [ ] **Step 1: Walk the spec's Inventory** (M-01 to M-40, the issues line, the #139 tasks and notes, the current-plan line). For each item, find it in its named destination and record `item → file:line` in `<scratchpad>/coverage.md`. Any item not found: add it to the destination, then re-run both checkers.

- [ ] **Step 2: Walk the old files** (`git show HEAD:dev/restructure/plan.md`, `git show HEAD:dev/restructure/todo.md`) paragraph by paragraph and confirm each rationale and item survives in substance, not just its tokens. Record any rewording that changes meaning and fix it.

- [ ] **Step 3: Sanitization read.** Read every changed file once for anything personal or off-topic (Global Constraints) and for any mention of a person that reads as an assignment.

- [ ] **Step 4: Run all checks a final time.**

Run: `python <scratchpad>/check_docs.py C:/Users/cmrnr/Documents/GitHub/genepio` → exit 0
Run: `python <scratchpad>/check_issues.py C:/Users/cmrnr/Documents/GitHub/genepio` → exit 0
Run: `python .claude/skills/decision-log/scripts/check_decision_log.py dev/restructure/decisions.tsv` → `0 errors, 0 warnings`
Run: `git status --short` → only the files listed in Tasks 2–6 plus the spec and this plan.

- [ ] **Step 5: Commit** — stop; report the coverage walk results and the full list of changed files to the human for review in GitHub Desktop.
