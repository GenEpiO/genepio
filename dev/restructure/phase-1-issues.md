# GenEpiO Phase 1 Issues

**Status:** proposed, pending harmonization with Charlie's roadmap (D012-D014, D017-D022). Nothing here assigns work.

**Scope:** the GitHub issues proposed for Phase 1 (the restructuring), grouped and ordered as in `phase-1-todo.md`, with what blocks each issue, the existing GitHub issues it links, and, where needed, the Published Content Preservation Check as its last checklist item. The why and the details of each work stream are in `phase-1-plan.md`; the zoomed-out view of all three phases is in `roadmap.md`.

**Milestone:** Phase 1 - Restructuring: an operational templates + components pipeline. The milestone is managed through one overarching issue (`P1`) that links the issues below with their dependencies.

## Overview

```
P1  Phase 1 overarching issue  [#139, or a new issue that links it]
├── X1  Published Content Preservation Check  (every "check: X1" issue needs it)
├── Work Stream 1 - Curation workbooks and templates
│   ├── 1a  Curation workbooks
│   ├── 1b  Template migration  (blocked by 1a; check: X1)
│   ├── 1c  Specification annotations template  (blocked by 1a; check: X1)
│   └── 1d  Archive the old curation workbook  (blocked by 1b, 3a, 5a)
├── Work Stream 2 - Orphaned and stale files
│   ├── 2a  Review `term_mapping.owl` and its SSSOM conversion  (#142)
│   └── 2b  Orphaned and stale files  (blocked by 4d; check: X1; #144; genepio:SNAP-002)
├── Work Stream 3 - SSSOM component
│   ├── 3a  SSSOM component  (blocked by 1a; check: X1; #103, #126)
│   └── 3b  Migrate `term_mapping.owl` content into the SSSOM component  (blocked by 2a, 3a; check: X1; #142)
├── Work Stream 4 - External import management
│   ├── 4a  Split ENVO and MONDO out of the general external import  (check: X1)
│   ├── 4b  Add the NCBO external import  (blocked by 4a; check: X1)
│   ├── 4c  Document OntoFox-managed vs ODK-managed external imports
│   └── 4d  Make the imports PURL serve current external imports  (genepio:SNAP-002)
├── Work Stream 5 - Geographical component setup
│   └── 5a  Geographical component  (blocked by 1a; check: X1)
├── Work Stream 6 - Information resources
│   ├── 6a  READMEs and naming check
│   ├── 6b  Pipeline manifest and diagrams
│   └── 6c  Finalize the manifest, diagrams and READMEs  (blocked by 1b, 1c, 2b, 3b, 4b, 5a, 6a, 6b)
└── Work Stream 7 - Foundation review
    └── 7a  Foundation review  (blocked by 1d, 4c, 6c)
```

How to read it: `P1` is the parent of every issue; work streams are groupings, not issues. "Blocked by" names issues that must be done first. "check: X1" means the issue's last task is the Published Content Preservation Check, so it cannot merge until `X1` exists and passes. `#n` are existing GitHub issues linked into that issue, and `genepio:SNAP-n` are Evidence Snapshots in `dev/evidence-snapshots/` with the background.

How to use the list:

- **An issue is a unit of work,** roughly one branch or sub-branch and one pull request. Its tasks are a checklist in the issue description; whoever takes the issue can turn a task into a sub-issue if it grows.
- **Branches** follow the team convention `{user}-{tag}-{context}` (wiki "Branch & Commit Tags"): the stream branch `{user}-restructure-ws<N>-<topic>`, with a sub-branch per issue if useful, or the GitHub issue number as the context once issues exist (`{user}-restructure-<issue#>`).
- **Phase 2 and 3 issues** are placed in `roadmap.md`.

---

## Before work starts

- [ ] Harmonize this plan with Charlie's roadmap, then mark D012–D014 and D017–D022 decided or revise them
- [ ] Create the Phase 1 milestone and issues on GitHub from `phase-1-issues.md`

---

## Cross-cutting

### P1 - Phase 1 overarching issue

**Blocked by:** none  
**Existing issues:** #139 (or a new issue that links it)  

Tracks the Phase 1 milestone and the dependencies between the issues below. Whether #139 becomes this issue or a new one links it for context is Charlie's call; add comments to #139 rather than edit the original. #139's last task reads "Convert external imports from ofn to owl"; it should read OWL → OFN (#101).

- [ ] Decide whether #139 is the overarching issue or is replaced by a new one that links it
- [ ] Fix the reversed direction in #139's last task (OWL → OFN, #101)
- [ ] Link every issue below to the overarching issue, with its "blocked by" dependencies

### X1 - Published Content Preservation Check

**Blocked by:** none  
**Existing issues:** none  

Cross-cutting guardrail (D013); see `phase-1-plan.md`, "Published Content Preservation Check". Every issue whose last task is this check cannot merge until it exists and passes.

- [ ] Build the Published Content Preservation Check: terms and their content compared with the root `genepio.owl` on `master` (SPARQL in `src/sparql/` or a ROBOT diff)
- [ ] Allow listed intended changes, and run the check in CI or as a documented pre-merge command

---

## Work Stream 1 - Curation workbooks and templates

### 1a - Curation workbooks

**Blocked by:** none  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws1-workbooks-templates`

Charlie has said she will start here. The SSSOM workbook also holds the geographical tabs (D014). The old GENEPIO_ROBOT Tables workbook stays unchanged.

- [ ] Draft standardized workbooks (temp, spec, SSSOM, branch) in the shared curation drive, tabs named `{category}_{name}`
- [ ] Decide which workbook columns are internal working columns and which go into the ROBOT templates
- [ ] Pull current content into the new workbooks as a proof of concept and review it
- [ ] Rename Google Sheets `temp_mint` tab to `temp_general`
- [ ] Confirm final set of templates and gSheet tab names with team

### 1b - Template migration

**Blocked by:** `1a`  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws1-workbooks-templates`

Content moves, not only file names; every row of every current template arrives in exactly one new template (D013). See the mapping table in `phase-1-plan.md`, Work Stream 1.

- [ ] Rename template files to `robot_{category}_{name}.tsv` convention
- [ ] Split `temporary_mint.tsv` into `robot_temp_obi.tsv`, `robot_temp_envo.tsv` and `robot_temp_general.tsv`
- [ ] Rename `specification_mint.tsv` to `robot_spec_merge.tsv` and fix the `robot_spec_values.tsv` entry in the components README
- [ ] Register `planned_obsolescence.ofn` in `genepio-odk.yaml` and move the temp templates to it
- [ ] Update `genepio-odk.yaml` template references to match new file names
- [ ] Point every template at its new workbook tab
- [ ] Verify build passes after rename (`sh run.sh make IMP=false PAT=false MIR=false`)
- [ ] Published Content Preservation Check (`X1`) passes for this issue's pull request

### 1c - Specification annotations template

**Blocked by:** `1a`  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws1-workbooks-templates`

Structure only, tested with proof-of-concept rows; filling it comes later (#140 depends on it).

- [ ] Create `robot_spec_annotations.tsv` with proof-of-concept rows wired into `specification.owl`
- [ ] Published Content Preservation Check (`X1`) passes for this issue's pull request

### 1d - Archive the old curation workbook

**Blocked by:** `1b`, `3a`, `5a`  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws1-workbooks-templates`

Only after every template target uses the new tabs (D014).

- [ ] Archive the old GENEPIO_ROBOT Tables workbook after a no-loss check

---

## Work Stream 2 - Orphaned and stale files

### 2a - Review `term_mapping.owl` and its SSSOM conversion

**Blocked by:** none  
**Existing issues:** #142  
**Branch:** `{user}-restructure-ws2-orphans`

An SSSOM conversion of `term_mapping.owl` already exists in the shared curation drive (noted in #142); some mappings recorded as exact are not quite exact. Damion's input decides what to keep; group review at OC/OR where unsure.

- [ ] Review and approve the existing SSSOM conversion of `term_mapping.owl`, with a content report for Damion before any changes
- [ ] Keep a record of obsolescence for content that is not kept
- [ ] Log the disposition of `term_mapping.owl` in `decisions.tsv`

### 2b - Orphaned and stale files

**Blocked by:** `4d`  
**Existing issues:** #144  
**Branch:** `{user}-restructure-ws2-orphans`

The OBO PURL `/obo/genepio/imports/` redirects to the repository-root `imports/` folder on `master`, so nothing there is moved or deleted before the PURL check. Only the root `imports/` task has to wait for `4d` (see `genepio:SNAP-002`); the other tasks can start earlier, for example as a sub-issue.

- [ ] Review `mapping_import.owl` - determine: integrate, archive, or delete
- [ ] Review `model_import.owl` - determine: integrate, archive, or delete (the repository-root `imports/` copy differs)
- [ ] Remove or archive the stale `src/ontology/genepio-merged.owl`
- [ ] Check what resolves through the `/obo/genepio/imports/` PURL and how the repository-root `imports/` folder relates to the current external imports, before changing it
- [ ] Scan `src/ontology/imports/` and `src/ontology/archive/` for any other unreferenced files
- [ ] Log each disposition decision in `decisions.tsv`
- [ ] Published Content Preservation Check (`X1`) passes for this issue's pull request

---

## Work Stream 3 - SSSOM component

### 3a - SSSOM component

**Blocked by:** `1a`  
**Existing issues:** #103, #126  
**Branch:** `{user}-restructure-ws3-sssom`

Scope in D019. FoodOn's SSSOM templates are a reference. Synonymy in SSSOM (#84) is phase 3.

- [ ] Create `src/templates/robot_sssom.tsv` with appropriate headers and one proof-of-concept row per annotation type
- [ ] Register `sssom.ofn` as a component in `genepio-odk.yaml` (with `use_template: TRUE`)
- [ ] Define which SSSOM mapping predicates to use for internal GENEPIO replacement mappings
- [ ] Add the deprecation-linkage overlay for externally imported terms (#103)
- [ ] Decide whether and how to use `dcterms:replaces` (#126) and log it in `decisions.tsv`
- [ ] Verify `sssom.ofn` builds correctly (`sh run.sh make IMP=false PAT=false MIR=false`)
- [ ] Published Content Preservation Check (`X1`) passes for this issue's pull request

### 3b - Migrate `term_mapping.owl` content into the SSSOM component

**Blocked by:** `2a`, `3a`  
**Existing issues:** #142  
**Branch:** `{user}-restructure-ws3-sssom`

- [ ] Migrate applicable content from `term_mapping.owl` (after Work Stream 2 audit)
- [ ] Published Content Preservation Check (`X1`) passes for this issue's pull request

---

## Work Stream 4 - External import management

### 4a - Split ENVO and MONDO out of the general external import

**Blocked by:** none  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws4-external-imports`

Counts from the earlier plan (212 ENVO, 47 MONDO entries) are approximate: a recount found 216 ENVO lines (202 unique IDs) and 47 MONDO lines (45 unique IDs). External imports stay OntoFox-managed (D018).

- [ ] Create `src/ontology/imports/envo_ontofox.txt` and extract ENVO entries from `general_ontofox.txt`
- [ ] Create `src/ontology/imports/mondo_ontofox.txt` and extract MONDO entries from `general_ontofox.txt`
- [ ] Register `envo` and `mondo` as external import products in `genepio-odk.yaml`
- [ ] Update the external import declarations in `genepio-edit.ofn` and `catalog-v001.xml` for ENVO and MONDO
- [ ] Verify full external import refresh (`sh run.sh make all_imports`)
- [ ] Published Content Preservation Check (`X1`) passes for this issue's pull request

### 4b - Add the NCBO external import

**Blocked by:** `4a`  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws4-external-imports`

- [ ] Decide: NCBO as its own external import file or added to general - log in `decisions.tsv`
- [ ] Add NCBO external import accordingly, with its declarations in `genepio-edit.ofn` and `catalog-v001.xml`
- [ ] Verify the external import refresh again (`sh run.sh make all_imports`)
- [ ] Published Content Preservation Check (`X1`) passes for this issue's pull request

### 4c - Document OntoFox-managed vs ODK-managed external imports

**Blocked by:** none  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws4-external-imports`

From the GenEpiO wiki instructions; the conversion itself is phase 3 (D018).

- [ ] Document why each external import is OntoFox-managed or ODK-managed, from the GenEpiO wiki

### 4d - Make the imports PURL serve current external imports

**Blocked by:** none  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws4-external-imports`

Found during planning and recorded in `genepio:SNAP-002` (`dev/evidence-snapshots/2026-12-22-imports-purl-serves-stale-root-copies.md`): `genepio-edit.ofn` declares its five external imports by `/obo/genepio/imports/` PURLs, which the catalog maps to `src/ontology/imports/` during the build, but the OBO PURL redirect serves the repository-root `imports/` copies, last changed 2021-2023. Read the snapshot first. `2b` waits for this issue before changing the root `imports/` folder.

- [ ] Read `genepio:SNAP-002` (`dev/evidence-snapshots/2026-12-22-imports-purl-serves-stale-root-copies.md`) for the full picture: what the PURL serves, the five stale copies, and the proposed check
- [ ] Decide what `/obo/genepio/imports/` should serve (the build's copies, release copies, or a redirect change requested upstream) and log it in `decisions.tsv`
- [ ] Bring the repository-root `imports/` copies of the five declared external imports in line with that decision
- [ ] Add a CI check that each declared external import's PURL target matches its catalog target
- [ ] Update `genepio:SNAP-002` (status, Status note and "After") once this is done

---

## Work Stream 5 - Geographical component setup

### 5a - Geographical component

**Blocked by:** `1a`  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws5-geographical`

GAZ stays as it is (no-loss rule); filling content and replacing GAZ are phase 3.

- [ ] Create `geographical.ofn` and register it in `genepio-odk.yaml`
- [ ] Create `robot_sssom_geoname.tsv` and `robot_sssom_wikidata.tsv` with proof-of-concept rows, from the `sssom_geoname` and `sssom_wikidata` tabs
- [ ] Fix the components README entries for the geographical templates and remove `robot_geographical.tsv`
- [ ] Verify the build, with `gazetteer.ofn` and `gaz_insdc_mapping.ofn` unchanged
- [ ] Published Content Preservation Check (`X1`) passes for this issue's pull request

---

## Work Stream 6 - Information resources

### 6a - READMEs and naming check

**Blocked by:** none  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws6-info-resources`

README summaries can be drafted with Claude (a #139 note) and then checked by hand.

- [ ] Update the components and templates READMEs with links to the TSV files and workbook tabs
- [ ] Check README names against D004 and the actual files

### 6b - Pipeline manifest and diagrams

**Blocked by:** none  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws6-info-resources`

Rhiannon's approach; see `phase-1-plan.md`, Work Stream 6. Can start any time against today's repository; finished in `6c`.

- [ ] Draw the overview diagrams (Mermaid): a high-level diagram plus a detailed one per component
- [ ] Draft `dev/pipeline/pipeline.yaml` from the repository evidence, marking inferred items `unverified`
- [ ] Review the manifest and add the external entities (`source: human`)
- [ ] Verify what each release file contains (count terms by ID prefix with ROBOT) and the README claims about `/imports/` and `genepio-merged.owl`
- [ ] Generate the context, build pipeline and release scope Mermaid views
- [ ] Add a script to regenerate the views and a CI check for build targets missing from the manifest

### 6c - Finalize the manifest, diagrams and READMEs

**Blocked by:** `1b`, `1c`, `2b`, `3b`, `4b`, `5a`, `6a`, `6b`  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws6-info-resources`

- [ ] Finalize the manifest and views after Work Streams 1–5

---

## Work Stream 7 - Foundation review

### 7a - Foundation review

**Blocked by:** `1d`, `4c`, `6c`  
**Existing issues:** none  
**Branch:** `{user}-restructure-ws7-foundation-review`

One-time review (D017) that models the routine team audits in phase 2.

- [ ] Schedule team review session after Work Streams 1–6 are merged
- [ ] Decide: which components (if any) should be absorbed back into `genepio-edit.ofn`
- [ ] Decide: which main-file terms (if any) should be extracted into templates or components
- [ ] Check every structure-only component against the foundational test
- [ ] Check that all READMEs are up to date
- [ ] Review GitHub issues the restructuring resolved or forgot
- [ ] Decide the role of each documentation channel together (D008): the ODK GitHub Pages site (keep, expand, or retire), the GitHub wiki, genepio.org, and the lab patterns/manual. See `phase-1-plan.md` Work Stream 7 for the site's context
- [ ] Decide whether to adopt a formal AI-use policy (one-page policy, trailer choice, recording checks performed). See `phase-1-plan.md` Work Stream 7
- [ ] Log outcomes in `decisions.tsv`, even if nothing changes
- [ ] Save the review checklist as the template for routine team audits
