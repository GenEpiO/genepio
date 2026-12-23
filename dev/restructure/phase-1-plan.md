# GenEpiO Phase 1 Plan: Repository Restructuring

**Status:** proposed, pending harmonization with Charlie's roadmap; see decisions D012–D014, D017–D022 in `decisions.tsv`. Nothing here assigns work: streams are picked up and assigned as the team goes.

**Scope:** Phase 1 in detail: why, the rules that bound it, the Published Content Preservation Check, the seven work streams and their order. The proposed GitHub issues for Phase 1, with what blocks each one, are in `phase-1-issues.md`; the zoomed-out view of all three phases is in `roadmap.md`; checklists are in `phase-1-todo.md`.

GenEpiO has migrated to ODK v1.6.1 and is transitioning from manual curation workflows to a templates + components model. Phase 1 is the restructuring that makes that model operational; its milestone is "Phase 1 - Restructuring: an operational templates + components pipeline" (D022). Decisions made during this process are recorded in `decisions.tsv`.

Sources: the foundation plan (2026-12-22), the 2026-12-22 internal planning meeting (transcript not committed, D011), GitHub issue #139 and the issues reviewed in that meeting. Design record: `dev/superpowers/specs/2026-12-22-restructuring-roadmap-design.md`.

---

## Principles

- **Foundational test (D012).** An item belongs in the restructuring if it is needed for the pipeline to be operational end to end, from the Google Sheets ROBOT template tabs, through the TSV files and components, to a passing build, with every source file having a known, working home and an accurate description. Anything that improves curation or adds capability is a later phase (`roadmap.md`).
- **Structure without content.** For components whose content comes later (geographical, specification annotations, SSSOM), the restructuring builds the structure and tests it with proof-of-concept rows: tabs, template files and component wiring confirmed to work. Filling and mapping the content comes later. This is so that, when the content is needed, nobody is stuck debugging the structure.
- **No loss of published content (D013).** Test with less content, but a branch may not merge if it drops existing content: any revision to a template or component that holds published GENEPIO content must have its full original content present before merging back. Terms that are already searchable must not disappear. See "Published Content Preservation Check" below.
- **Workbooks (D014).** The restructuring targets new, standardized curation workbooks in the shared curation drive. The old GENEPIO_ROBOT Tables workbook stays as is until every template target has switched, and is archived only once a check confirms no data will be lost.
- **Each stream leaves the pipeline working.** When a stream modifies part of the pipeline, the whole pipeline is operational by the time the stream ends: no part of it working on one branch and part on another.
- **Major areas get their own branch,** without breaking the work into many small branches. One branch per stream is likely; sub-branches are possible.
- **Operational first, perfect structure later.** The goal is to get the templates + components model operational, not to find the perfect structure for the ROBOT tables. What gets merged back, pulled out, and how the final structure looks is decided in the foundation review (Work Stream 7) and later audits.
- **Working directly in a template or in a separate working document** is decided case by case. Working directly in a template is fine as long as the curation status makes clear the content is not a release; both options should stay available.
- **No assignments.** People and existing work mentioned below (for example an existing SSSOM conversion, or someone's input on a review) are notes on the stream, not assignments.
- **Reserved terms (D020).** "Slot" means only a LinkML schema slot (specification work); an entry in `genepio-odk.yaml` is a "component entry" or an "external import entry". "Import" is always qualified: an **external import** is an imported external ontology module (`src/ontology/imports/`, `*_import.owl`, managed through OntoFox or ODK); an **internal import** is a GENEPIO component (`src/ontology/components/`, often built from `src/templates/`) imported into `genepio-edit.ofn`.

## Published Content Preservation Check

A cross-cutting guardrail (D013), built before the first merge of Work Streams 1–5 (issue `X1` in `phase-1-issues.md`).

Before a stream branch merges, compare the branch build with the last release. The baseline is the root `genepio.owl` on `master`, which is what the OBO PURL serves (`http://purl.obolibrary.org/obo/genepio.owl`); the git tags (`v0.9`, `v2021-05-24`) are too old to serve as the baseline.

The check covers **terms and their content**: every GENEPIO term present in the release must still be present, or be formally deprecated (`owl:deprecated` with `IAO:0100001` where applicable), and its content must survive: labels, definitions, `mentions` axioms, cross-references and other annotations and axioms, and the GAZ–INSDC mappings. Additions are allowed. Intended changes or removals are allowed only when listed in the pull request. A term or content that disappears without being listed fails the check. Moving rows between templates or components (Work Stream 1) passes only if every moved row arrives with its content.

The mechanism is left to whoever builds the check (a SPARQL check in `src/sparql/` run by `make test`, or a ROBOT diff step); it must run in CI or as a documented pre-merge command, and it blocks the merge of Work Streams 1–5. It is a candidate Evidence Snapshot if it ever catches a loss. The same no-loss rule applies at the workbook level when the old workbook is archived (Work Stream 1).

---

## Work Stream 1: Curation workbooks and templates

One stream because the workbooks and the templates are too interwoven to implement separately: each template's new name, split and target component depends on its workbook tab, and the tabs exist to feed those templates. Sub-branches are possible; it has one parent issue. Charlie has said she will start with the workbook part (a starting point, not an assignment of the whole stream).

**Workbooks.**

- New standardized workbooks in the shared curation drive, one per category (temp, spec, SSSOM, branch), each a workbook with tabs named to match the templates (`{category}_{name}`), starting from the structure in `src/templates/README.md`. The SSSOM workbook also holds the geographical tabs (`sssom_geoname`, `sssom_wikidata`; Work Stream 5).
- The current GENEPIO_ROBOT Tables workbook is kept as is during the transition; content is pulled into the new workbooks as a proof of concept and reviewed in January.
- Decide which workbook columns are internal working columns (for example current curator) versus columns that go into the ROBOT template.
- Brand-new workbooks (SSSOM) start with proof-of-concept rows.

**Templates and components.**

The current template files in `src/templates/` use ad hoc names (`specification.tsv`, `temporary_mint.tsv`, etc.). These need to be renamed to the standard `robot_{category}_{name}.tsv` convention (D004) and their corresponding entries in `genepio-odk.yaml` updated to match. A new component, `planned_obsolescence.ofn`, needs to be wired in as a component entry. The Google Sheets curation workbook tab names must also be aligned - specifically, the `temp_mint` tab needs to be renamed `temp_general`. Confirm the final set of templates and tab names with the team, and verify the build.

This is **more than renaming: content moves**, because some file changes are not one-to-one. Today all five templates build `specification.owl` (`genepio-odk.yaml`, `templates:` under `specification.owl`).

| current file (rows incl. headers) | becomes | component |
|---|---|---|
| `specification.tsv` (9) | `robot_spec.tsv` | `specification.owl` |
| `specification_field.tsv` (526) | `robot_spec_field.tsv` | `specification.owl` |
| `specification_enum.tsv` (8) | `robot_spec_enum.tsv` | `specification.owl` |
| `specification_mint.tsv` (440) | `robot_spec_merge.tsv` (tab `spec_merge`) | `specification.owl` |
| `temporary_mint.tsv` (71) | split into `robot_temp_obi.tsv`, `robot_temp_envo.tsv`, `robot_temp_general.tsv` | moves to new `planned_obsolescence.ofn` |
| - | `robot_spec_annotations.tsv` (new) | `specification.owl` |

- Temp terms move out of the templates feeding `specification.owl` into the templates feeding `planned_obsolescence.ofn`. Temporary term templates are for terms expected to go to another ontology: one each for OBI and ENVO because they are so large, and a general one for the others. Further per-ontology temp templates (if one ontology grows large within general) are later.
- `specification_mint.tsv` becomes `robot_spec_merge.tsv`, as the templates README describes. Its rows are technically values, but they are spread across many branches, so the long-term aim (phase 3) is to merge them, or move them into branch templates that are meaningful to GENEPIO rather than to the current specification workflow.
- Fix the components README, which names this file `robot_spec_values.tsv` (tab `spec_values`).
- **Specification annotations:** create `robot_spec_annotations.tsv` (tab `spec_annotations`) wired into `specification.owl`, with proof-of-concept rows that build. Filling it is later (#140 depends on it).
- Several templates can feed one component. A branch component (for example a data entity branch) can draw on many branch templates with different structures; branches are managed per component rather than per template, which keeps them modular and easy to move to a different component.
- Point every template at its new workbook tab (downloading a tab by hand counts as operational; a build that pulls directly from the workbooks is phase 3).

**Switch-over.** Once every template target uses the new tabs, archive the old workbook, only after a check confirms no data loss (same no-loss rule). This comes near the end of the restructuring.

No-loss rule applies throughout: every row of every current template arrives in exactly one new template with its full content, checked by the Published Content Preservation Check.

**Why:** Consistent naming ties each template file to its Google Sheets source tab and makes the category of a file obvious at a glance. The build pipeline (`genepio-odk.yaml`) references template files by name, so mismatches break the build. Standardized workbooks make each tab match its template, instead of one workbook mixing every kind of table and its history.

**Branch:** `{user}-restructure-ws1-workbooks-templates`

---

## Work Stream 2: Orphaned and stale files

Three files in `src/ontology/imports/` are not imported anywhere in `genepio-edit.ofn` and have no active build role: `term_mapping.owl`, `mapping_import.owl`, and `model_import.owl`. Each needs a content review followed by a decision to integrate, archive, or delete. `term_mapping.owl` is the highest priority - it has 104 annotation assertions from an older Protégé workspace and may contain mappings worth preserving. A report to Damion is the first step before any changes are made. Log each disposition in `decisions.tsv`.

- **`term_mapping.owl` (#142):** an SSSOM conversion of its mappings already exists in the shared curation drive (noted in #142, 2026-06-26), with a link to the source file; some mappings recorded as exact are not quite exact. The first step is now reviewing and approving that conversion, with Damion's input on what to keep, and group review at OC/OR where unsure. Even if the content is obsolete, keep a record of obsolescence. Content that survives moves to the SSSOM component (Work Stream 3).
- **`src/ontology/genepio-merged.owl` (#144):** stale, not part of the ODK workflow; referenced only by `src/ontology/archive/Makefile`. Remove or archive.
- **Repository-root `imports/` folder:** 31 older files, including second copies of `term_mapping.owl`, `mapping_import.owl` (identical to the copy in `src/ontology/imports/`) and `model_import.owl` (differs). The OBO PURL configuration redirects `http://purl.obolibrary.org/obo/genepio/imports/` to `https://raw.githubusercontent.com/GenEpiO/genepio/master/imports/`, so these files may be resolved by older releases or users. Nothing in it is deleted or moved without checking what resolves through that PURL and deciding (logged) how to keep it working. What the PURL should serve is decided in Work Stream 4 (issue `4d`); the root copies of the five declared external imports are older than the build's (`genepio:SNAP-002`).
- Also scan `src/ontology/imports/` and `src/ontology/archive/` for any other unreferenced files.

**Why:** Orphaned files accumulate silently and confuse contributors about what is canonical. Cleaning them up reduces maintenance surface and makes the import structure legible.

**Branch:** `{user}-restructure-ws2-orphans`

---

## Work Stream 3: SSSOM component

Create `src/templates/robot_sssom.tsv`, which generates `src/ontology/components/sssom.ofn` via ROBOT template, registered as a component entry in `genepio-odk.yaml` with `use_template: TRUE`. Like the other components, it is built when the ontology is built rather than brought in by hand as an external import. This component addresses three scenarios not currently handled: (a) cross-ontology term mappings currently stranded in `term_mapping.owl` (after the orphan audit), (b) GENEPIO-internal replacement mappings for non-OBOF-compatible terms that cannot be formally deprecated (for example NCIT terms GENEPIO no longer uses, whose users need redirecting to the terms now used in the models), and (c) deprecation linkage for externally imported terms whose upstream deprecation pathways are not pulled in by MIREOT - users holding old IRIs can follow these mappings to find current replacements. Define which SSSOM mapping predicates to use for internal GENEPIO replacement mappings; migrate content after the Work Stream 2 review; verify the build.

Scope (D019):

- In the restructuring: the base SSSOM mappings, including `term replaced by` annotations, and the deprecation-linkage overlay for externally imported terms (#103, approved at OC/OR 2026; scenario (c)).
- Decide whether and how to use `dcterms:replaces` (#126): for an externally imported term that replaces a GENEPIO term within the ontology without deprecating it, searchable on OLS (also applicable to FoodOn). It may be stored in the SSSOM file. Log the decision.
- Proof of concept: the SSSOM tab starts with one row per annotation type, to show where the build breaks. FoodOn has working SSSOM templates, though mostly for external (Wikidata-style) mappings rather than this full use; use them as a reference.
- Not in the restructuring: managing all synonymy in SSSOM (#84; phase 3); the SSSOM explainer protocol (#146; phase 2).

**Why:** The current ontology has no structured place for replacement mappings that fall outside the standard `owl:deprecated` / `IAO:0100001` pathway. This creates a gap for users migrating from older versions of GENEPIO.

**Branch:** `{user}-restructure-ws3-sssom`

---

## Work Stream 4: External import management

`src/ontology/imports/general_ontofox.txt` currently contains 3196 lines mixing terms from roughly 15 ontologies, including 212 ENVO entries and 47 MONDO entries (approximate: a recount found 216 ENVO lines with 202 unique IDs, and 47 MONDO lines with 45 unique IDs; recount when splitting). ENVO and MONDO should each get their own OntoFox files (`envo_ontofox.txt`, `mondo_ontofox.txt`) and be registered as separate external import products in `genepio-odk.yaml`. A new NCBO external import also needs to be added, either as its own file or appended to general (log the choice). All changes require corresponding updates to `genepio-edit.ofn` and `catalog-v001.xml`; verify with `sh run.sh make all_imports`.

Scope (D018):

- All external imports operational, with a clear way to add and remove terms. External imports stay OntoFox-managed in the restructuring.
- Bring the GenEpiO wiki's instructions on OntoFox-managed versus ODK-managed external imports into the design work, including why each external import uses which (some sources are not set up for, or not compatible with, ODK management).
- Not in the restructuring: converting OntoFox external imports to ODK-managed ones (phase 3; a one-to-one conversion would lose the intermediate classes the branches need; to be planned with Damion, since the ODK change came from him and the work may also help FoodOn), external import file clean-up (#125) and OWL → OFN (#101).
- Check, as part of the PURL question in Work Stream 2, how the root `imports/` folder relates to the current external imports.
- **The imports PURL (issue `4d`, `genepio:SNAP-002`):** `genepio-edit.ofn` declares its external imports by `/obo/genepio/imports/` PURLs; the catalog maps them to `src/ontology/imports/` during the build, but the OBO PURL redirect serves the repository-root `imports/` copies, which are older for all five declared external imports. Decide what the PURL should serve (the build's copies, release copies, or a redirect change requested upstream), log it, bring the root copies in line, and add a CI check that each PURL target matches its catalog target. Issue `2b` waits for this before changing the root `imports/` folder. Full background: `dev/evidence-snapshots/2026-12-22-imports-purl-serves-stale-root-copies.md`.

**Why:** A single monolithic external import file is hard to audit, slow to refresh selectively, and obscures which ontologies GENEPIO actually depends on. Separate files allow targeted refreshes and make dependency changes visible in PRs.

**Branch:** `{user}-restructure-ws4-external-imports`

---

## Work Stream 5: Geographical component setup

- Create `geographical.ofn` and its templates `robot_sssom_geoname.tsv` and `robot_sssom_wikidata.tsv`, with proof-of-concept rows, and their tabs (`sssom_geoname`, `sssom_wikidata`) in the new SSSOM workbook (Work Stream 1). GeoNames and Wikidata content goes into `geographical.ofn` (decided at an earlier team meeting). These two SSSOM templates *are* the geographical term templates: D004's `sssom` category names the kind of template, not the component it feeds, so no new category is needed.
- Fix the components README: it lists these two templates under `sssom.ofn`, and lists a separate `robot_geographical.tsv` that is not planned.
- GAZ stays as it is: `gazetteer.ofn` and `gaz_insdc_mapping.ofn` already work as standalone components and keep working unchanged (no-loss rule). Whether they are later merged into `geographical.ofn` is a phase 3 question. No external import changes are needed in this stream.
- Not in the restructuring: filling and mapping content, the queryable backbone for GeoNames, and replacing GAZ with the new geographic terms (after stakeholder discussion, per the templates README).

**Why:** GeoNames and Wikidata mappings are planned to replace GAZ in time; having the component, templates and tabs tested now means the content can be added later without debugging the structure. It is kept separate from Work Stream 1 because it is a new component with its own open decisions, and it only needs Work Stream 1's tabs.

**Branch:** `{user}-restructure-ws5-geographical`

---

## Work Stream 6: Information resources

From #139 ("information resources") and the meeting.

- **READMEs.** The components and templates READMEs describe each component, list its source templates with links to the TSV files, and link each tab name to its Google Sheet, kept accurate and maintained, so that someone can navigate from a README to the TSV or the workbook tab directly. A separate tracking file that the READMEs are regenerated from was suggested; in the restructuring, accurate READMEs suffice, and the generated version is phase 3. README summaries can be drafted with Claude (a #139 note) and then checked by hand.
- **Overview diagrams** (Mermaid) of how the new ODK structure fits together: templates feed components (internal imports), which feed the edit file and the releases; what you see with and without external imports; how to find things. A high-level diagram plus a detailed one per component (as done for DataFlow). A visual anchors conversations where the same word means different things in different contexts, helps newcomers, and helps when presenting to non-technical stakeholders; later polished for the manuscript and the website.
- **Pipeline manifest and diagrams** (Rhiannon's approach). The goal is a data-flow view of the repository that shows how its files interact with each other and with entities outside it, which files are editable and which are generated, and the scope of each consolidated file (for example all GenEpiO content with or without external imports).
  - **Manifest:** `dev/pipeline/pipeline.yaml`, extracted from the evidence in the repository: `src/ontology/Makefile` and `genepio.Makefile`, `genepio-odk.yaml`, the `Import(...)` declarations in `genepio-edit.ofn`, `catalog-v001.xml`, the external import term lists and OntoFox files in `src/ontology/imports/`, the ROBOT templates, `src/scripts/`, and `.github/workflows/` (`qc.yml`, `docs.yml`). Nodes have `path`, `role`, `edited_by`, `generated_by` and `scope`; edges have `from`, `to`, `command` and `evidence` (file and line). Anything inferred rather than read from a file is marked `unverified`.
  - **Human review:** a curator reviews the manifest, then adds the external entities, marked `source: human`. Known candidates: the curation workbooks in the shared drive (Work Stream 1), the OntoFox service, the ODK Docker image (`run.sh`), the OBO PURLs (including `/obo/genepio/imports/`, which points at the repository-root `imports/` folder; Work Stream 2), GitHub Actions, the GitHub Pages site (D007), and the lookup services (OLS, Ontobee).
  - **Three Mermaid views** generated from the manifest: context (the repository and the entities outside it), build pipeline (templates → components, the internal imports → edit file → release files, plus external imports), and release scope (what each release file contains). Colours: green = editable, gray = generated, blue = external; the role is also shown in each node's label or shape, so the views do not rely on colour alone.
  - **Facts to verify, not assume:** which release files the Makefile builds (`genepio.owl`, `genepio-base.owl`, `genepio-full.owl`, `genepio-simple.owl`, `genepio.obo` are committed at the root); what each one contains, checked by a count of terms by ID prefix with ROBOT; the README's claim that `genepio.owl` imports terms from over 25 OBO Foundry ontologies "as listed in the /imports/ folder"; and the README's `robot convert -i genepio-merged.owl` example, since `genepio-merged.owl` is the stale file in Work Stream 2 (#144).
  - **Regeneration and check:** a script that regenerates the three views from the manifest, and a CI check that fails when a build target in the Makefiles is missing from the manifest, so the description stays accurate after the restructuring.
  - **Timing:** a first manifest can be drafted against today's repository to help orientation, but it is finalized after Work Streams 1–5 change the structure.
  - Where the views end up (READMEs, the wiki, the manuscript) is open; the working files stay in `dev/` (D006).
- **Naming check** of both READMEs against D004 (`robot_{category}_{name}.tsv`) and against the actual files (the `robot_geographical.tsv` and `robot_spec_values.tsv` entries are fixed in Work Streams 5 and 1; fix them here if those streams have not).
- **`CLAUDE.md` accuracy:** its description of `src/ontology/components/` listed component files that do not exist; corrected with this plan (2026-12-22), and re-checked here.

**Why:** The foundational test requires every source file to have an accurate description; a structure people cannot find their way around is not operational for them.

**Branch:** `{user}-restructure-ws6-info-resources` (or `{user}-docs-<context>` for documentation-only work)

---

## Work Stream 7: Foundation review

**What:** After all execution branches are merged, the team should review the restructured repo and decide: (a) whether any components should be absorbed back into `genepio-edit.ofn`, (b) whether any terms currently hardcoded in the main file should be extracted into templates or components (for example an identifiers branch, or a messy branch pulled out so it is ready for later review and added as a later milestone), (c) what role each documentation channel plays, and (d) whether to adopt a formal AI-use policy for the repository (both below). This is a deliberate checkpoint, not an open-ended task (D017).

Also:

- Check every structure-only component against the foundational test (structure built, proof-of-concept rows build, tabs and external imports confirmed).
- Check that all READMEs are up to date: links to the right files, names, tabs.
- Review GitHub issues for anything the restructuring resolved or forgot; close or relink.
- Record the outcome in the decision log even if nothing changes, as a record for transparency.
- Run it as a repeatable checklist and record: it models the routine team audits every 3–6 months planned after the restructuring (`roadmap.md`, phase 2).

**Why:** The restructuring creates the machinery for modular curation, but whether the right terms are in the right places is a judgment call that benefits from seeing the whole picture after the dust settles.

**Documentation channels (open decision D008):** GenEpiO currently has four overlapping places for documentation, and their roles should be decided together rather than one at a time:

- **GitHub Pages site** (`https://genepio.github.io/genepio/`): generated by ODK, not designed for GenEpiO. ODK's `documentation_system: mkdocs` setting in `genepio-odk.yaml` produced `mkdocs.yaml`, `.github/workflows/docs.yml` and the `docs/` pages in the ODK 1.6.1 upgrade. The workflow builds `docs/` and deploys it to the `gh-pages` branch on every push to `master` (last deployed 2026-05-20, MkDocs 1.5.3). It holds only ODK boilerplate: getting started, cite, contributing and the standard ODK workflow guides (some of which refer to a `main` branch; GenEpiO uses `master`). Nothing in the repo or in `src/metadata/genepio.md` (the OBO Foundry homepage is the GitHub repo) links to it. It keeps running unchanged for now and is not linked from the root README (D007). Options: keep as ODK reference pages, grow into GenEpiO user documentation, or retire it (disable `docs.yml` and/or change the ODK documentation setting, keeping `gh-pages` if it may return).
- **GitHub wiki** for the repository.
- **genepio.org**, the project's main site (consortium, design information, GEEM), maintained outside this repository.
- **The lab's patterns/manual** of shared practices.

The outcome should say which audience and content each channel serves, where internal versus public documentation lives (internal documents are in `dev/` per D006), and what links to what.

**AI-use policy:** Contributors use Claude Code on this repository, and its use is currently recorded only by a convention in `CLAUDE.md`: Claude never commits, and every commit message it drafts ends with `Co-Authored-By: Claude Code (<model name>)`. The team should decide whether to replace this with a short, formal policy. A starting point is the one-page policy in "Should Commits Say That AI Helped? Trailers, Settings and Policy" (AquilaX Research, 2026-12-21, https://aquilax.ai/blog/track-ai-generated-code-commits):

1. The person who opens the pull request owns the change and can explain it.
2. Agents that commit on their own use their own account or a fixed trailer set in configuration, not typed by hand.
3. Pull requests with a large generated part say so in the description, naming the tool and how the change was tested.
4. Nobody is penalised for disclosing AI use.
5. Tests, review and scanning are the same for all code, whether AI-assisted or not.

Questions to settle alongside it:

- **Which trailer:** the article recommends `Assisted-by:` (used by LLVM) rather than `Co-Authored-By:` for tools, so that contributor counts from git history stay about people. It also notes that a trailer must be in the last paragraph of the message, and that squash merges can drop it.
- **Recording checks performed:** whether commit messages or pull request descriptions should also say what verification was done on AI-assisted work (tests or QC run, independent subagent review, decision-log checker), since a label alone says nothing about quality.
- **Configuration over habit:** Claude Code can set its commit and pull request attribution text in `.claude/settings.json`, which would make the trailer consistent for everyone instead of relying on `CLAUDE.md`. In this repository Claude does not commit, so this only matters if that changes.
- **Review cadence:** the article suggests checking periodically (e.g. quarterly) whether the recorded information is actually used, and dropping the rule if it is not.

**Timing:** Post-merge milestone - after Work Streams 1–6 are complete.

**Branch:** `{user}-restructure-ws7-foundation-review`

---

## Order

Dependencies, not assignments. The issue-level order is in `phase-1-issues.md`.

| # | Work stream | Can start |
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

Decisions made during this restructuring are recorded in `dev/restructure/decisions.tsv` (current proposals: D012–D014, D017–D022).

---

## Appendix: old work stream numbering

The streams were renumbered on 2026-12-22 so that the numbers follow the rough order of work (D021).

| old (foundation plan) | new |
|---|---|
| Work Stream 1 - Template and Component Migration, plus the new workbook stream | Work Stream 1 - Curation workbooks and templates |
| Work Stream 2 - Orphaned File Audit | Work Stream 2 - Orphaned and stale files |
| Work Stream 3 - SSSOM Component | Work Stream 3 - SSSOM component |
| Work Stream 4 - Import Management | Work Stream 4 - External import management |
| - (new) | Work Stream 5 - Geographical component setup |
| - (new) | Work Stream 6 - Information resources |
| Work Stream 5 - Final Team Review | Work Stream 7 - Foundation review |

Decision rows D008, D009 and D010 still say "Work Stream 5"; their `notes_editable` records that it is now Work Stream 7. The dated 2026-12-22 foundation design and plan in `dev/superpowers/` are left as written.
