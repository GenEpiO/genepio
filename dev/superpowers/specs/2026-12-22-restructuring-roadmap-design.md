# GenEpiO Restructuring Plan and Roadmap: Design

**Date:** 2026-12-22
**Branch:** `rhi-refactor-templates-components`
**Status:** proposed; to be harmonized with Charlie's roadmap draft before any work stream starts
**Sources:** the 2026-12-22 internal planning meeting (transcript kept outside the repository, per D011), GitHub issues #139 and the issues reviewed in that meeting, the current `dev/restructure/plan.md` and `todo.md`, and repository recon on 2026-12-22.

---

## Intent and why

The foundation branch set up the planning machinery (plan, to-do list, decision log). The 2026-12-22 meeting reviewed that plan, walked through open GitHub issues, and agreed on how the restructuring should be bounded and sequenced. This design turns that into four committed outputs:

1. a revised restructuring plan (what the restructuring is, and its work streams),
2. a roadmap of phases beyond the restructuring, with a proposed GitHub milestone and issue structure,
3. a table of those milestones and issues that a script could later turn into GitHub issues,
4. updated to-do checklists and `(proposed)` decision rows.

They serve two uses: Rhiannon and Charlie harmonize them with Charlie's own roadmap draft, and the harmonized version is shown at the team roadmapping session and used to set up GitHub milestones and issues. Nothing in them assigns work.

The overriding requirement for this work: **nothing of value from the meeting, from #139, or from the existing plan gets lost.** The transcript is not committed, so these documents must carry every project-relevant item it contains (see the Inventory below).

## Goals

- Rewrite `dev/restructure/plan.md` around the foundational test, the no-loss rule, and the revised work streams (below), keeping every item and rationale in the current plan.
- Create `dev/restructure/roadmap.md`: phases 1–3, the proposed milestone / parent issue / sub-issue / "blocked by" structure, and where each GitHub issue reviewed in the meeting fits.
- Create `dev/restructure/roadmap-issues.tsv`: one row per proposed milestone and issue (format below), consistent with `roadmap.md`.
- Rewrite `dev/restructure/todo.md` as one checklist per work stream, plus cross-cutting items.
- Append `(proposed)` rows to `dev/restructure/decisions.tsv` (list below) and pass the checker.
- Update `dev/HANDOFF.md` Next Actions to point at harmonization with Charlie's roadmap.
- Add a renumbering note to `notes_editable` of D008, D009 and D010 ("Work Stream 5 is now Work Stream 7 (foundation review), renumbered 2026-12-22"), and update the stream references in `dev/README.md` ("the five work streams", "Work Stream 5").
- Add the reserved-terms rule to `CLAUDE.md` (Inventory M-14, M-39).

## Non-goals

- Starting any work stream, creating branches, or editing ontology sources, templates, ODK config or imports.
- Creating, editing, closing or linking GitHub issues, milestones or projects (the table is input for that later step, after harmonization).
- A script that creates issues from the table (later, once both plans agree).
- Assigning people to streams or issues.

## Anti-goals (failure even if the files exist)

- An item from the meeting, #139 or the current plan silently dropped or watered down.
- Personal or off-topic material from the meeting carried into the repository (D011).
- Mentions of people read as assignments.
- `plan.md`, `roadmap.md`, `roadmap-issues.tsv` and `todo.md` disagreeing with each other.
- Proposals written as if decided.

## Constraints

- Internal documents live in `dev/`, never `docs/` (D006). No new links to the GitHub Pages site outside `dev/` (CLAUDE.md).
- Decision rows follow the decision-log skill: restate-and-supersede, all 12 columns for structural rows, checker must pass.
- Claude does not commit; the human commits in GitHub Desktop (D009).
- Reserved terms: "slot" means only a LinkML schema slot (specification work); an entry in `genepio-odk.yaml` is a "component entry" or an "external import entry". "Import" is always qualified: an **external import** is an imported external ontology module (`src/ontology/imports/`, `*_import.owl`, managed through OntoFox or ODK); an **internal import** is a GENEPIO component (`src/ontology/components/`, often built from `src/templates/`) imported into `genepio-edit.ofn` (see Inventory items M-14 and M-39).

## Approaches considered

- **A. Rewrite `plan.md` in place.** One file holds the test, streams, phases and GitHub structure. Simple, but mixes restructuring detail with later-phase ideas, and harmonizing the roadmap would mean editing the restructuring plan itself.
- **B. Split the restructuring plan from the roadmap.** `plan.md` holds only the restructuring; `roadmap.md` holds the phases and the GitHub structure. The roadmap can change during harmonization without disturbing the plan.
- **C. B plus a machine-readable issue table.** Adds `roadmap-issues.tsv` so the agreed structure can later be created in GitHub by script (an aim raised in the meeting).

**Chosen: C** (Rhiannon), with the instruction to proceed with caution and attention to detail so that nothing of value is lost.

---

## Decided in the conversation (2026-12-22)

These come from Rhiannon in this session and from the meeting. All stay `proposed` until harmonized with Charlie's roadmap.

1. **Foundational test.** An item belongs in the restructuring if it is needed for the pipeline to be operational end to end, from the Google Sheets ROBOT template tabs, through the TSV files and components, to a passing build, with every source file having a known, working home and an accurate description. Anything that improves curation or adds capability is a later phase.
2. **Structure without content.** For components whose content comes later (geographical, specification annotations, SSSOM), the restructuring builds the structure and tests it with proof-of-concept rows: tabs, template files, component wiring and (for geographical) imports confirmed to work as needed. Filling and mapping the content, and replacing GAZ with the new geographic terms, come later.
3. **No loss of published content.** Test with less content, but a branch may not merge if it drops existing content: any revision to a template or component that holds published GENEPIO content must have its full original content present before merging back. Terms that are already searchable must not disappear.
4. **Workbooks.** The restructuring streams target new, standardized workbooks that Charlie makes in the shared curation drive, starting from the structure already laid out (the templates README). The old GENEPIO_ROBOT Tables workbook stays as is until all targets have switched to the new tabs, and is archived only once the team is confident no data will be lost. Charlie starts with the workbook part of Work Stream 1.
5. **The foundation review is one-time** (old Work Stream 5, now Work Stream 7): it closes the restructuring. It also models how routine team audits should run after the restructuring.
6. **Streams may be revised and may grow** beyond the original five.
7. **No assignments.** Streams are picked up and assigned as the team goes. One branch per stream is likely; sub-branches are possible. Mentions of people and existing work (for example the existing SSSOM conversion of `term_mapping.owl`) are recorded as notes on the relevant stream, not as assignments.
8. **#101 is correct** (import files from OWL to OFN). The last task in #139 ("Convert external imports from ofn to owl") has the direction reversed.
9. **Harmonize first.** After this plan is written, Rhiannon checks in with Charlie's roadmapping and the two plans are harmonized before anyone starts a work stream.
10. **Builder-check answers (2026-12-22).** The Published Content Preservation Check covers terms and their content. Template migration moves content, not only file names: `temporary_mint.tsv` splits into the OBI, ENVO and general temp templates feeding `planned_obsolescence.ofn`, and `specification_mint.tsv` becomes `robot_spec_merge.tsv`. GAZ stays as it is for now. GeoNames and Wikidata content goes into `geographical.ofn` through the two `robot_sssom_*` templates.

## Proposals made by Claude and accepted in the conversation

- Downloading a tab by hand counts as operational for the restructuring; a build that pulls directly from the sheets (the connection to ask Anoosha about) is phase 3.
- The no-loss rule is enforced by an automated check rather than by care alone (see Cross-cutting guardrail).
- ~~Workbook setup and switch-over is its own stream.~~ Replaced: Rhiannon merged workbooks and templates into one stream (Work Stream 1), because they are too interwoven to implement separately; SSSOM and geographical setup stay separate streams.
- GitHub structure: one milestone per roadmap phase; within the restructuring milestone, one parent issue per stream with sub-issues; "blocked by" links for ordering; each stream has a suggested branch name; whether #139 becomes the restructuring parent issue or is replaced is Charlie's call (as agreed in the meeting).

---

## The restructuring (phase 1): work streams

Streams are **numbered in rough order of work** (Rhiannon chose renumbering, 2026-12-22). Old numbers from the 2026-12-22 foundation plan map as follows: old 1 (template and component migration) and the new workbook stream → **1**; old 2 → **2**; old 3 → **3**; old 4 → **4**; new geographical setup → **5**; new information resources → **6**; old 5 (final team review) → **7**. Decision rows D008, D009 and D010 say "Work Stream 5"; their wording stays, and each gets a `notes_editable` note: "Work Stream 5 is now Work Stream 7 (foundation review), renumbered 2026-12-22". The dated 2026-12-22 foundation design and plan are left unchanged as historical records.

Suggested branch names follow the team's wiki convention `{user}-{tag}-{context}` ("Branch & Commit Tags"), as `{user}-restructure-ws<N>-<topic>`; the `{user}` part is left open, since streams are unassigned. Once issues exist, the issue number can be the context (`{user}-restructure-142`); documentation-only work may use `{user}-docs-<context>`.

### Cross-cutting guardrail: Published Content Preservation Check

Before a stream branch merges, compare the branch build with the last release. The baseline is the root `genepio.owl` on `master`, which is what the OBO PURL serves (`http://purl.obolibrary.org/obo/genepio.owl`); the git tags (`v0.9`, `v2021-05-24`) are too old to serve as the baseline. The check covers **terms and their content** (Rhiannon, 2026-12-22): every GENEPIO term present in the release must still be present, or be formally deprecated (`owl:deprecated` with `IAO:0100001` where applicable), and its content must survive: labels, definitions, `mentions` axioms, cross-references and other annotations and axioms, and the GAZ–INSDC mappings. Additions are allowed. Intended changes or removals are allowed only when listed in the pull request. A term or content that disappears without being listed fails the check. Moving rows between templates or components (Work Stream 1) passes only if every moved row arrives with its content. The design leaves the mechanism to the builder of the check (a SPARQL check in `src/sparql/` run by `make test`, or a ROBOT diff step); it must run in CI or as a documented pre-merge command, and it blocks the merge of Work Streams 1–5. Candidate Evidence Snapshot if it ever catches a loss. The same rule applies at the workbook level when the old workbook is archived (Work Stream 1).

### Work Stream 1 — Curation workbooks and templates

One stream because the workbooks and the templates are too interwoven to implement separately (Rhiannon, 2026-12-22): each template's new name, split and target component depends on its workbook tab, and the tabs exist to feed those templates. Sub-branches are possible; it has one parent issue. Charlie starts here, with the workbook part (her stated starting point, not an assignment of the whole stream).

**Workbooks.**
- New standardized workbooks in the shared curation drive, one per category (temp, spec, SSSOM, branch), each with tabs named to match the templates (`{category}_{name}`), starting from the structure in the templates README. The SSSOM workbook also holds the geographical tabs (`sssom_geoname`, `sssom_wikidata`; Work Stream 5).
- The current GENEPIO_ROBOT Tables workbook is kept as is during the transition; content is pulled into the new workbooks as a proof of concept and reviewed in January.
- Decide which workbook columns are internal working columns (for example current curator) versus columns that go into the ROBOT template.
- Brand-new workbooks (SSSOM) start with proof-of-concept rows.

**Templates and components.** Keeps everything in the current plan: rename `src/templates/*.tsv` to `robot_{category}_{name}.tsv` (D004), update `genepio-odk.yaml` references, wire in `planned_obsolescence.ofn`, rename the `temp_mint` tab to `temp_general`, confirm the final set of templates and tab names with the team, verify the build.

This is **more than renaming: content moves** (Rhiannon, 2026-12-22), because some file changes are not one-to-one. Today all five templates build `specification.owl` (`genepio-odk.yaml`, `templates:` under `specification.owl`).

| current file (rows incl. headers) | becomes | component |
|---|---|---|
| `specification.tsv` (9) | `robot_spec.tsv` | `specification.owl` |
| `specification_field.tsv` (526) | `robot_spec_field.tsv` | `specification.owl` |
| `specification_enum.tsv` (8) | `robot_spec_enum.tsv` | `specification.owl` |
| `specification_mint.tsv` (440) | `robot_spec_merge.tsv` (tab `spec_merge`) | `specification.owl` |
| `temporary_mint.tsv` (71) | split into `robot_temp_obi.tsv`, `robot_temp_envo.tsv`, `robot_temp_general.tsv` | moves to new `planned_obsolescence.ofn` |
| — | `robot_spec_annotations.tsv` (new) | `specification.owl` |

- Temp terms move out of the templates feeding `specification.owl` into the templates feeding `planned_obsolescence.ofn`. OBI, ENVO and general are the priority split; further per-ontology temp templates (if one ontology grows large within general) are later.
- `specification_mint.tsv` becomes `robot_spec_merge.tsv`, as the templates README describes. Its rows are technically values, but they are spread across many branches, so the long-term aim (phase 3) is to merge them, or move them into branch templates that are meaningful to GENEPIO rather than to the current specification workflow.
- Fix the components README, which names this file `robot_spec_values.tsv` (tab `spec_values`).
- **Specification annotations:** create `robot_spec_annotations.tsv` (tab `spec_annotations`) wired into `specification.owl`, with proof-of-concept rows that build. Filling it is later (#140 depends on it).
- Point every template at its new workbook tab (manual download counts as operational).

**Switch-over.** Once every template target uses the new tabs, archive the old workbook, only after a check confirms no data loss (same no-loss rule). This comes near the end of the restructuring.

No-loss rule applies throughout: every row of every current template arrives in exactly one new template with its full content, checked by the Published Content Preservation Check.

### Work Stream 2 — Orphaned and stale file audit

Keeps everything in the current plan (`term_mapping.owl`, `mapping_import.owl`, `model_import.owl` in `src/ontology/imports/`; report to Damion before changes; log each disposition).

Additions and notes:
- `term_mapping.owl` (#142): an SSSOM conversion of its mappings already exists in the shared curation drive (noted in #142, 2026-06-26), with a link to the source file; some mappings recorded as exact are not quite exact. First step is now reviewing and approving that conversion, with Damion's input on what to keep, and group review at OC/OR where unsure. Even if obsolete, keep a record of obsolescence. Content that survives moves to the SSSOM component (Work Stream 3).
- `src/ontology/genepio-merged.owl` (#144): stale, not part of the ODK workflow; referenced only by `src/ontology/archive/Makefile`. Remove or archive.
- **Repository-root `imports/` folder** (found in recon): 31 older files, including second copies of `term_mapping.owl`, `mapping_import.owl` (identical to `src/ontology/imports/`) and `model_import.owl` (differs). The OBO PURL configuration redirects `http://purl.obolibrary.org/obo/genepio/imports/` to `https://raw.githubusercontent.com/GenEpiO/genepio/master/imports/`, so these files may be resolved by older releases or users. Nothing in it is deleted or moved without checking what resolves through that PURL and deciding (logged) how to keep it working.
- Also scan `src/ontology/imports/` and `src/ontology/archive/` for other unreferenced files.

### Work Stream 3 — SSSOM component

Keeps everything in the current plan: `robot_sssom.tsv` → `sssom.ofn`, registered with `use_template: TRUE`; the three scenarios (stranded cross-ontology mappings from `term_mapping.owl`; GENEPIO-internal replacement mappings for terms that cannot be formally deprecated, e.g. NCIT terms we no longer use but whose users need redirecting; deprecation linkage for externally imported terms whose upstream deprecations MIREOT does not pull in); choose mapping predicates; migrate content after Work Stream 2; verify build.

Scope set by the meeting:
- In the restructuring: the base SSSOM mappings, including `term replaced by` annotations, and the deprecation-linkage overlay for externally imported terms (#103, approved at OC/OR 2026; it is the current plan's scenario (c)).
- Decide whether and how to use `dcterms:replaces` (#126): for an externally imported term that replaces a GENEPIO term within the ontology without deprecating it, searchable on OLS (also applicable to FoodOn). It may be stored in the SSSOM file. Log the decision.
- Proof-of-concept: the SSSOM tab starts with one row per annotation type, to show where the build breaks. FoodOn has working SSSOM templates, though mostly for external (Wikidata-style) mappings rather than this full use; use as a reference.
- Not in the restructuring: managing all synonymy in SSSOM (#84; phase 3); the SSSOM explainer protocol (#146; phase 2).

### Work Stream 4 — External import management

Keeps everything in the current plan: split ENVO (212 entries) and MONDO (47 entries) out of `general_ontofox.txt` into their own OntoFox files and external import products; add NCBO (own file or general, logged); update `genepio-edit.ofn` and `catalog-v001.xml`; verify `make all_imports`.

Scope set by the meeting:
- All external imports operational, with a clear way to add and remove terms. External imports stay OntoFox-managed in the restructuring.
- Bring the GenEpiO wiki's instructions on OntoFox-managed versus ODK-managed external imports into the design work, including why each external import uses which (some sources are not set up for or compatible with ODK management).
- Not in the restructuring: converting OntoFox external imports to ODK-managed ones (phase 3; a one-to-one conversion would lose the intermediate classes the branches need; to be done with Damion, since the ODK change came from him and the work may also help FoodOn), external import file clean-up (#125) and OWL → OFN (#101).
- Check, as part of the PURL question in Work Stream 2, how the root `imports/` folder relates to the current external imports.

### Work Stream 5 — Geographical component setup

- Create `geographical.ofn` and its templates `robot_sssom_geoname.tsv` and `robot_sssom_wikidata.tsv`, with proof-of-concept rows, and their tabs (`sssom_geoname`, `sssom_wikidata`) in the new SSSOM workbook (Work Stream 1). GeoNames and Wikidata content goes into `geographical.ofn` (decided at an earlier team meeting). These two SSSOM templates *are* the geographical term templates: D004's `sssom` category names the kind of template, not the component it feeds, so no new category is needed.
- Fix the components README: it lists these two templates under `sssom.ofn`, and lists a separate `robot_geographical.tsv` that is not planned.
- GAZ stays as it is: `gazetteer.ofn` and `gaz_insdc_mapping.ofn` already work as standalone components and keep working unchanged (no-loss rule). Whether they are later merged into `geographical.ofn` is a phase 3 question. No external import changes are needed in this stream.
- Not in the restructuring: filling and mapping content, the queryable backbone for GeoNames, and replacing GAZ with the new geographic terms (after stakeholder discussion, per the templates README).
- Kept separate from Work Stream 1 (Rhiannon, 2026-12-22): it is a new component with its own open decisions, and it only needs Work Stream 1's tabs.

### Work Stream 6 — Information resources

From #139 ("information resources") and the meeting:
- Components and templates READMEs describe each component, list its source templates with links to the TSV files, and link each tab name to its Google Sheet, kept accurate. A separate tracking file that the READMEs are regenerated from was suggested in the meeting; in the restructuring, accurate READMEs suffice, and the generated version is phase 3.
- Overview diagrams (Mermaid) of how the new ODK structure fits together: templates feed components (internal imports), which feed the edit file and the releases; what you see with and without external imports; how to find things. A high-level diagram plus a detailed one per component (as done for DataFlow). Useful for newcomers and for presenting to non-technical stakeholders; later polished for the manuscript and the website.
- **Pipeline manifest and diagrams** (Rhiannon's approach, 2026-12-22, adapted to this plan). The goal is a data-flow view of the repository that shows how its files interact with each other and with entities outside it, which files are editable and which are generated, and the scope of each consolidated file (for example all GenEpiO content with or without external imports).
  - **Manifest:** `dev/pipeline/pipeline.yaml`, extracted from the evidence in the repository: `src/ontology/Makefile` and `genepio.Makefile`, `genepio-odk.yaml`, the `Import(...)` declarations in `genepio-edit.ofn`, `catalog-v001.xml`, the external import term lists and OntoFox files in `src/ontology/imports/`, the ROBOT templates, `src/scripts/`, and `.github/workflows/` (`qc.yml`, `docs.yml`). Nodes have `path`, `role`, `edited_by`, `generated_by` and `scope`; edges have `from`, `to`, `command` and `evidence` (file and line). Anything inferred rather than read from a file is marked `unverified`.
  - **Human review:** a curator reviews the manifest, then adds the external entities, marked `source: human`. Known candidates: the curation workbooks in the shared drive (Work Stream 1), the OntoFox service, the ODK Docker image (`run.sh`), the OBO PURLs (including `/obo/genepio/imports/`, which points at the repository-root `imports/` folder; Work Stream 2), GitHub Actions, the GitHub Pages site (D007), and the lookup services (OLS, Ontobee).
  - **Three Mermaid views** generated from the manifest: context (the repository and the entities outside it), build pipeline (templates → components, the internal imports → edit file → release files, plus external imports), and release scope (what each release file contains). Colours: green = editable, gray = generated, blue = external. *(Claude's addition: also mark the role in each node's label or shape, so the views do not rely on colour alone.)*
  - **Facts to verify, not assume:** which release files the Makefile builds (`genepio.owl`, `genepio-base.owl`, `genepio-full.owl`, `genepio-simple.owl`, `genepio.obo` are committed at the root); what each one contains, checked by counting terms by ID prefix with ROBOT; the README's claim that `genepio.owl` imports terms from over 25 OBO Foundry ontologies "as listed in the /imports/ folder"; and the README's `robot convert -i genepio-merged.owl` example, since `genepio-merged.owl` is the stale file in Work Stream 2 (#144).
  - **Regeneration and check:** a script that regenerates the three views from the manifest, and a CI check that fails when a build target in the Makefiles is missing from the manifest, so the description stays accurate. *(Claude's call: both are in Work Stream 6 rather than phase 3, because the CI check keeps the foundational test's "accurate description" true after the restructuring.)*
  - **Timing:** a first manifest can be drafted against today's repository to help orientation, but it is finalized after Work Streams 1–5 change the structure.
  - Where the views end up (READMEs, the wiki, the manuscript) is open; the dated working files stay in `dev/` (D006).
- A naming check of both READMEs against D004 (`robot_{category}_{name}.tsv`) and against the actual files (the `robot_geographical.tsv` and `robot_spec_values.tsv` entries are fixed in Work Streams 5 and 1; fix them here if those streams have not).
- Correct `CLAUDE.md`'s description of `src/ontology/components/`, which lists component files that do not exist (`specification_field.ofn`, `specification_enum.ofn`, `specification_mint.ofn`, `temporary_mint.ofn`); those are template TSVs feeding `specification.owl`. *(Found in the builder check.)*
- The reserved-terms rule (Constraints) is added to `CLAUDE.md` by this planning work, not left to this stream.

### Work Stream 7 — Foundation review (one-time)

Keeps everything in the current plan (old Work Stream 5, "Final Team Review"): after the other restructuring streams merge, decide (a) whether any components should be absorbed back into `genepio-edit.ofn`, (b) whether any main-file terms should be extracted into templates or components (for example an identifiers branch, or a messy branch pulled out so it is ready for later review and added as a later milestone), (c) the role of each documentation channel (D008, with the full context kept in `plan.md`), (d) whether to adopt a formal AI-use policy (D010, with the full context kept in `plan.md`). A deliberate checkpoint, not an open-ended task.

Additions:
- Check every structure-only component against the foundational test (structure built, proof-of-concept rows build, tabs and external imports confirmed).
- Check that all READMEs are up to date: links to the right files, names, tabs.
- Review GitHub issues for anything the restructuring resolved or forgot; close or relink.
- Record the outcome in the decision log even if nothing changes (a record for transparency).
- Model for routine team audits: run it so that it can be repeated (a checklist and record), since routine audits every 3–6 months are planned after the restructuring (phase 2).

### Order (dependencies, not assignments)

| # | Workstream | Can start |
|---|---|---|
| 1 | Curation workbooks and templates | first |
| 2 | Orphaned and stale files | any time (independent of 1) |
| 3 | SSSOM component | setup needs its tab from 1; content needs the `term_mapping.owl` review from 2 |
| 4 | External import management | any time (independent of 1) |
| 5 | Geographical component setup | needs its tabs from 1 |
| 6 | Information resources | alongside; finishes after the others |
| 7 | Foundation review | last |

- The Published Content Preservation Check is built before the first merge of Work Streams 1–5.
- Archiving the old workbook comes near the end of Work Stream 1, after all targets have switched.

---

## The roadmap (`roadmap.md`)

Three phases, from the meeting ("restructuring of the ontology; defining the protocols; streamlining them"):

- **Phase 1 — Restructuring.** Work Streams 1–7 above.
- **Phase 2 — Protocols.** Curate with the new structure, record what does not work, and define the protocols from real use:
  - Every protocol has a detailed step-by-step version and a quick-reference version at the top; protocol pages include a "relevant file structure" section showing which files are editable (format used on the existing wiki pages, praised by newer users).
  - A protocols milestone gathering the protocol issues, including a deprecation protocol and the SSSOM explainer (#146).
  - A GENEPIO contributing guide (the repository has a copy based on FoodOn's `CONTRIBUTING.md`), with a copy on the wiki or manual: who can request a term, how terms are added. Can be drafted earlier but needs the restructure in place.
  - Standardize the wiki page structure (overview, relevant file structure, quick reference, detailed steps).
  - Recorded training sessions that show the protocols in use.
  - Routine team audits every 3–6 months, modeled on the foundation review, Work Stream 7 (for example a dev-meeting sprint), with outcomes logged in the decision log.
- **Phase 3 — Streamlining.** Added after the protocols are in use:
  - Convert OntoFox imports to ODK-managed ones without losing intermediate classes; import clean-up and removal of commented-out entries (#125); OWL → OFN for imports and possibly other intermediate files (#101; #101 and #125 overlap and could be merged); a human-readable way to manage import files (for example sheets).
  - Build pulls templates directly from the workbooks.
  - Synonymy managed in SSSOM: SKOS and OMO synonym annotations, updated templates (#84).
  - Controlled data entry so curators cannot enter the wrong relationship (Damion's feature exploration).
  - READMEs generated from a tracking file.
  - Documentation possibly moved to a Markdown-managed site, with AI help to derive quick references and file-structure sections from long-form protocols (ties into D008).
  - Geographical content: fill and map, then replace GAZ (after stakeholder discussion); decide whether `gazetteer.ofn` and `gaz_insdc_mapping.ofn` merge into `geographical.ofn`.
  - Merge the `robot_spec_merge.tsv` values, or move them into branch templates meaningful to GENEPIO; further per-ontology temp templates if one grows large within general.
- **Later and ongoing issue work** (placed by the builder in phase 2, phase 3 or a "Later" milestone, as noted):
  - #167 curation status `example to be eventually removed` (IAO:0000002) on the value specification branch: a good first trial of extracting a branch into a template (phase 2 or 3), plus the wider question of an "archival" curation status for external terms GENEPIO no longer uses but cannot deprecate (a possible request or discussion with IAO).
  - #140 user definition guidance property: after the restructuring, but a priority within the next couple of months.
  - #131 deduplicate and merge specification terms: check what an earlier merged PR already did.
  - #104 unused annotation properties clean-up.
  - Instance audit (issue number not captured in the meeting record; to be identified), including how multi-valued fields such as "diagnostic PCR value 1/2/3" are handled; related to the LinkML model work.
  - An NCIT review parent issue grouping the NCIT-related issues (branch definitions, anatomical structure, system and substance branch).
  - The `rdf:type` annotation brought in through the general import (Damion's issue; needs debugging to find the source).
  - Stale issue triage at OC/OR: close issues no longer applicable.
  - Monthly GENEPIO community meetings (#114): need the restructuring and the contributing workflow first.
- **Outside this repository's roadmap, noted for context:** a GenEpiO manuscript (restructuring, how the systems were adapted beyond ODK, curation protocols, resources, AI agents; Evidence Snapshots and diagrams feed it), example knowledge graphs, the overview diagrams polished for the manuscript and the website, and the import checker (specification work in another repository).

### GitHub structure (proposed)

- One milestone per phase (Phase 1, Phase 2, Phase 3) and possibly a "Later" milestone.
- A restructuring parent issue (#139 or its replacement; Charlie's call), with one parent issue per work stream as its sub-issues, and the stream's tasks as sub-issues of those.
- Existing issues linked under the right parent; duplicates closed with a pointer.
- "Sub-issue" (parent) means the issue is part of that milestone or stream's work; "blocked by" means it cannot be done until the other is done, without being part of it.
- An issue per person can later group sub-issues as an assignment, when people join.
- A GitHub Project for the GenEpiO roadmap, in the GenEpiO organization rather than the lab's larger project, if the repository owners grant the permissions. It would also serve as a proof of concept.

### Issue table (`roadmap-issues.tsv`)

Tab-separated, UTF-8, one header row. Columns:

| column | meaning |
|---|---|
| `key` | stable local key (`M1`, `WS3`, `WS3.2`, `X04`), used by `parent` and `blocked_by` |
| `kind` | `milestone`, `parent`, `task`, `existing` |
| `title` | issue or milestone title as it would appear on GitHub |
| `milestone` | key of the milestone row |
| `parent` | key of the parent row, empty for milestones and top-level parents |
| `blocked_by` | space-separated keys |
| `github_issue` | existing issue number (`#142`) if one exists, else empty |
| `action` | `create`, `link` (existing issue goes under parent), `close-duplicate`, `fix-text` (for example #139's reversed task), `none` |
| `branch` | suggested branch name, streams only |
| `notes` | context, people mentioned (as notes, not assignees), sources |

No assignee column (decision 7). Rows mirror `roadmap.md` and `todo.md` exactly. Status of the whole table: proposed.

---

## Proposed decision rows

Appended to `decisions.tsv` with `status` `proposed`, `decided_by` `agent` (drafted), `source` `conversation 2026-12-22 (planning meeting, transcript not committed)`; full 12-column rows for structural ones. Each becomes `decided` after harmonization (Rule 6).

| proposed row | supersedes / related |
|---|---|
| D012 Foundational test (decision 1) including structure-without-content (decision 2) | related D003 |
| D013 No-loss merge rule and the automated Published Content Preservation Check (terms and their content, baseline `master`'s `genepio.owl`, listed intended changes allowed) | related D012 |
| D014 Workbooks: new standardized workbooks in the shared curation drive are the targets; old workbook archived after a no-loss check (decision 4) | related D004 |
| D015 Work streams 1–7 numbered in rough order of work (workbooks and templates merged into Work Stream 1; old Work Stream 5 is now 7), one branch per stream (sub-branches allowed), no assignments, plan split into `plan.md`, `roadmap.md`, `roadmap-issues.tsv` | related D003 D006 |
| D016 Roadmap phases and GitHub structure (milestone per phase, parent issue per stream, blocked-by, Project in the GenEpiO organization) | related D015 |
| D017 Work Stream 7 (formerly 5) is a one-time foundation review that models routine team audits every 3–6 months after the restructuring | related D008 D010 |
| D018 External imports stay OntoFox-managed during the restructuring; conversion to ODK-managed imports and OWL → OFN are phase 3 | related D015 |
| D019 SSSOM scope in the restructuring: base mappings, `term replaced by`, the deprecation-linkage overlay (#103) and a decision on `dcterms:replaces`; synonymy in SSSOM is phase 3 | related D015 |
| D020 Reserved terms in project text and Claude output: "slot" means only a LinkML schema slot (specification work); an entry in `genepio-odk.yaml` is a "component entry" or an "external import entry". "Import" is always qualified: an **external import** is an imported external ontology module (`src/ontology/imports/`, `*_import.owl`, managed through OntoFox or ODK); an **internal import** is a GENEPIO component (`src/ontology/components/`, often built from `src/templates/`) imported into `genepio-edit.ofn` | — |

## Inventory: every item from the sources and where it goes

Each item must appear in the named destination(s). `P` = `plan.md`, `R` = `roadmap.md`, `T` = `todo.md`, `I` = `roadmap-issues.tsv`, `D` = decision row, `C` = `CLAUDE.md`.

**Meeting (M):**

| # | item | destination |
|---|---|---|
| M-01 | Streams leave the pipeline fully operational when each ends (no half-working pipeline across branches) | P (principles), D015 |
| M-02 | Avoid many small branches; major areas get their own branch | P, D015 |
| M-03 | Temp templates: one each for OBI and ENVO (large), a general one for others | P WS1 (already in templates README) |
| M-04 | Several templates can feed one component; branch component with many branch TSVs (for example data entity) managed per component | P WS1, WS6 |
| M-05 | Restructuring goal is operational, not the perfect structure; final structure decided in WS7 | P, D012, D017 |
| M-06 | Checkpoints match curation status levels; more statuses can be added | R phase 2, P WS7 |
| M-07 | Review GitHub issues for forgotten items | P WS7, I |
| M-08 | SSSOM general mappings including `term replaced by`; NCIT replacement use case | P WS3, D019 |
| M-09 | Try the structure in real curation and record what we don't like | R phase 2 |
| M-10 | Workbooks by category (branch, SSSOM, spec) with tabs | P WS1, D014 |
| M-11 | Ask Anoosha about a build connection pulling from the tabs | R phase 3 |
| M-12 | Newcomer use: curate a branch in one file, draft definitions, training exercise | R phase 2 |
| M-13 | Working directly in a template vs separate working doc: case by case; curation status must make clear it is not a release; have both options | P (principles), R phase 2 |
| M-14 | "Slot" only in the LinkML schema sense | C, D020 |
| M-40 | Pipeline manifest `dev/pipeline/pipeline.yaml` with evidence, a human review step, three Mermaid views (context, build pipeline, release scope; green editable, gray generated, blue external), facts to verify, a regeneration script and a CI check (Rhiannon's notes, 2026-12-22) | P WS6, T, I |
| M-39 | Always say whether an import is external (ontology modules in `imports/`) or internal (components); added by Rhiannon after the meeting | C, D020 |
| M-15 | Controlled data entry (Damion's feature exploration) | R phase 3 |
| M-16 | Linked, accurate READMEs; possible tracking file to regenerate them | P WS6, R phase 3 |
| M-17 | `term_mapping.owl` report to Damion; keep a record of obsolescence | P WS2 |
| M-18 | Overview diagrams (Mermaid), high-level and per component; later polished for manuscript and website | P WS6, R (outside) |
| M-19 | Evidence Snapshots feed manuscript and training | R (outside) |
| M-20 | Manuscript, knowledge graphs | R (outside) |
| M-21 | SSSOM component works like other components at build time | P WS3 |
| M-22 | Wiki instructions on OntoFox vs ODK external imports; why each | P WS4 |
| M-23 | OntoFox → ODK conversion is thoughtful work (intermediate classes), possibly its own workflow step; with Damion; may help FoodOn | R phase 3, D018 |
| M-24 | Manage imports from TSVs in the browser | R phase 3 |
| M-25 | Standardize wiki structure; relevant-file-structure sections (editable vs not) | R phase 2 |
| M-26 | Quick reference plus detailed protocol for all documentation and training | R phase 2 |
| M-27 | Possibly a Markdown-managed documentation site, AI-assisted quick refs | R phase 3, related D008 |
| M-28 | Phases: restructuring / protocols / streamlining; the roadmap is presented at the team roadmapping session; milestones and blockers let work be handed to others | R |
| M-29 | Foundation review (WS7) one-time; routine audits every 3–6 months; may be a dev-meeting sprint; log outcomes even when nothing changes | P WS7, R phase 2, D017 |
| M-30 | Final planning step: milestone, issue and branch-name structure for GitHub issues and Projects; to-do lists paired with milestones or parent issues | R, I |
| M-31 | Process for future planning: feed transcripts to pull out milestones | R (process note) |
| M-32 | Parent issue(s) for the restructure with existing issues linked; sub-issues vs blocked-by meaning | R GitHub structure |
| M-33 | GenEpiO GitHub Project, permissions from repository owners | R GitHub structure |
| M-34 | #139: add comments rather than edit the original; Charlie decides whether it is the parent or replaced | R, I |
| M-35 | Old workbook kept; new workbooks drafted from today's structure; SSSOM workbook starts with test rows; FoodOn references | P WS1, WS3 |
| M-36 | Decide internal-only workbook columns vs ROBOT columns | P WS1 |
| M-37 | Per-person assignment issues with sub-issues for newcomers | R GitHub structure |
| M-38 | Rhiannon and Charlie each draft a roadmap and harmonize | P status, HANDOFF |

**Issues reviewed (I):** #139 (parent; tasks below), #167, #146, #144, #142, #140, #131, #126, #125, #114, #104, #103, #101, #84, NCIT-related issues (numbers not captured), the `rdf:type` annotation issue (number not captured), the instance audit issue (number not captured), the import checker issue (other repository), the contributing guidance issue (number not captured). #110 and #63 were closed during the meeting and need no row. Destinations as given in the streams and roadmap above.

**#139 tasks (G):** SSSOM component and template → WS3; specification annotations template → WS1; geographical component and templates → WS5; information resources → WS6; separate ENVO and MONDO → WS4; "convert external imports from ofn to owl" → `fix-text` (should read OWL → OFN, #101; phase 3). #139 notes: individual branch tables could have their own ID range like FoodOn → R phase 2/3 (branch extraction); SPARQL query to get branch slims in config → R phase 3; README summaries generated with Claude → WS6; hackathon idea of a checker that finds `replaces` values and suggests the preferred option (for example GAZ picklists to Wikidata labels) → R phase 3. #139 drafted structure → already reflected in the templates and components READMEs.

**Current plan (E):** every paragraph of the old `plan.md` Work Streams 1–5 (now 1–4 and 7), including the full documentation-channels and AI-use-policy context, is kept in the new `plan.md` (moved, not shortened). Every `todo.md` item is kept.

---

## What is left to the builder

- Exact wording and section order of each document, within the content above.
- Mechanism for the Published Content Preservation Check (SPARQL vs ROBOT diff), described in the stream tasks only as a requirement; building it is a stream task, not part of this work.
- Final `key` scheme and titles in `roadmap-issues.tsv`.
- Placement of "later" issues between phase 2, phase 3 and a "Later" milestone, where this design leaves it open.
- A coverage check before handing over. The Inventory below is the agreed source for coverage: it was drawn from the transcript in this session, and the transcript is not available to later builders. Walk the Inventory and confirm every item is in its destination; walk the old `plan.md` and `todo.md` and confirm every item survives.

## Calls made by Claude (to check)

- Branch names follow the team convention on the wiki page "Branch & Commit Tags" (`{user}-{tag}-{context}`): `{user}-restructure-ws<N>-<topic>`, with `{user}` filled by whoever picks the stream up, and the issue number usable as context once issues exist (for example `{user}-restructure-142`). Documentation-only streams may use `{user}-docs-<context>`.
- Accurate READMEs in the restructuring; the generated README tracking file in phase 3.
- The reserved-terms rule written into `CLAUDE.md` as part of this work (it was agreed in the meeting and affects Claude immediately), rather than waiting for WS6.
- #103 placed in the restructuring (WS3), since it is the current plan's scenario (c), while #84 is phase 3.
- The repository-root `imports/` PURL check added to WS2 and WS4.

---

## Amendments after review (2026-12-22)

Rhiannon reviewed the first version of the documents and changed the following; where this section and the text above disagree, this section wins.

- `plan.md` is renamed `phase-1-plan.md`. Each document states its scope at the top: `roadmap.md` is the zoomed-out view of all three phases (Phase 1 stays in it as a summary); `phase-1-plan.md` is Phase 1 in detail; `phase-1-issues.md` lists the Phase 1 issues; `todo.md` is the Phase 1 To-Do Tracker only.
- The "Old numbering" table moves to an appendix at the end of `phase-1-plan.md`.
- `roadmap-issues.tsv` is dropped. In its place, `phase-1-issues.md` is a readable list of the Phase 1 issues in executable order (no issue listed before one that blocks it), kept as a separate file so it can be compared with the plan before deciding whether to merge them.
- An issue is a PR-sized unit of work with its tasks as a checklist; whoever takes the issue may turn a task into a sub-issue, case by case. Phase 1 has 18 issues instead of one issue per task. `todo.md` groups its checklists by the same issues.
- Milestones are the phases, named for the objective each works towards: "Phase 1 — Restructuring: an operational templates + components pipeline", "Phase 2 — Protocols: curation protocols defined from real use", "Phase 3 — Streamlining: easier, more automated curation". Each milestone is managed through one overarching issue with dependencies; "Later" items have no milestone until placed.
- Decision rows: D015 and D016 are withdrawn and replaced by D021 (streams and documents) and D022 (milestones and issues); the renumbering notes on D008–D010 point to D021.
- Spelling: Anoosha.

## Amendments after second review (2026-12-22)

Rhiannon's second review changed the following; where this section and the text above disagree, this section wins.

- `todo.md` is renamed `phase-1-todo.md` (the Phase 1 To-Do Tracker).
- `phase-1-issues.md` is rebuilt with `phase-1-todo.md` as its baseline: the same work stream and issue grouping, order, headings and tasks. Each issue adds what blocks it, its existing GitHub issues, its branch and a short note, and, where the issue changes published content (2b, 4a, 4b, 1b, 1c, 3a, 5a, 3b), the Published Content Preservation Check as its last checklist item. An overview tree of the issue codes and their relations is at the top. It is no longer ordered for execution; the tree and "blocked by" lines carry the dependencies. `phase-1-plan.md` keeps its own structure.
- The no-loss check is named the **Published Content Preservation Check** (issue `X1`) everywhere, including D013.
- D022's wording now describes the issue list as grouped like the to-do, rather than in executable order.
- Em dashes are replaced with hyphens in `phase-1-plan.md`, `phase-1-todo.md`, `phase-1-issues.md` and `roadmap.md` (decision IDs and en-dash ranges unchanged); the work stream headings in `phase-1-plan.md` use a colon ("Work Stream 1: Curation workbooks and templates").
- Issue 1b's "Verify build passes" task no longer repeats the check, which is its last checklist item.
