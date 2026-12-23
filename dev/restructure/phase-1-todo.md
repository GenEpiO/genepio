# GenEpiO Phase 1 To-Do Tracker

**Status:** proposed, pending harmonization with Charlie's roadmap (decisions D012–D014, D017–D022). Items are not assigned; pick them up and assign as you go.

**Scope:** Phase 1 (the restructuring) only; phases 2 and 3 are not tracked here. Checklists are grouped by work stream and then by the proposed GitHub issue they belong to (`phase-1-issues.md`, where the issues are listed in executable order). See `phase-1-plan.md` for context on each item and `roadmap.md` for the zoomed-out view. Log decisions in `decisions.tsv` before making structural changes.

---

## Before work starts

- [ ] Harmonize this plan with Charlie's roadmap, then mark D012–D014 and D017–D022 decided or revise them
- [ ] Create the Phase 1 milestone and issues on GitHub from `phase-1-issues.md`

---

## Cross-cutting

### P1 - Phase 1 overarching issue

- [ ] Decide whether #139 is the overarching issue or is replaced by a new one that links it
- [ ] Fix the reversed direction in #139's last task (OWL → OFN, #101)
- [ ] Link every issue below to the overarching issue, with its "blocked by" dependencies

### X1 - Published Content Preservation Check

- [ ] Build the Published Content Preservation Check: terms and their content compared with the root `genepio.owl` on `master` (SPARQL in `src/sparql/` or a ROBOT diff)
- [ ] Allow listed intended changes, and run the check in CI or as a documented pre-merge command

---

## Work Stream 1 - Curation workbooks and templates

### 1a - Curation workbooks

- [ ] Draft standardized workbooks (temp, spec, SSSOM, branch) in the shared curation drive, tabs named `{category}_{name}`
- [ ] Decide which workbook columns are internal working columns and which go into the ROBOT templates
- [ ] Pull current content into the new workbooks as a proof of concept and review it
- [ ] Rename Google Sheets `temp_mint` tab to `temp_general`
- [ ] Confirm final set of templates and gSheet tab names with team

### 1b - Template migration

- [ ] Rename template files to `robot_{category}_{name}.tsv` convention
- [ ] Split `temporary_mint.tsv` into `robot_temp_obi.tsv`, `robot_temp_envo.tsv` and `robot_temp_general.tsv`
- [ ] Rename `specification_mint.tsv` to `robot_spec_merge.tsv` and fix the `robot_spec_values.tsv` entry in the components README
- [ ] Register `planned_obsolescence.ofn` in `genepio-odk.yaml` and move the temp templates to it
- [ ] Update `genepio-odk.yaml` template references to match new file names
- [ ] Point every template at its new workbook tab
- [ ] Verify build passes after rename (`sh run.sh make IMP=false PAT=false MIR=false`)

### 1c - Specification annotations template

- [ ] Create `robot_spec_annotations.tsv` with proof-of-concept rows wired into `specification.owl`

### 1d - Archive the old curation workbook

- [ ] Archive the old GENEPIO_ROBOT Tables workbook after a no-loss check

---

## Work Stream 2 - Orphaned and stale files

### 2a - Review `term_mapping.owl` and its SSSOM conversion

- [ ] Review and approve the existing SSSOM conversion of `term_mapping.owl`, with a content report for Damion before any changes
- [ ] Keep a record of obsolescence for content that is not kept
- [ ] Log the disposition of `term_mapping.owl` in `decisions.tsv`

### 2b - Orphaned and stale files

- [ ] Review `mapping_import.owl` - determine: integrate, archive, or delete
- [ ] Review `model_import.owl` - determine: integrate, archive, or delete (the repository-root `imports/` copy differs)
- [ ] Remove or archive the stale `src/ontology/genepio-merged.owl`
- [ ] Check what resolves through the `/obo/genepio/imports/` PURL and how the repository-root `imports/` folder relates to the current external imports, before changing it
- [ ] Scan `src/ontology/imports/` and `src/ontology/archive/` for any other unreferenced files
- [ ] Log each disposition decision in `decisions.tsv`

---

## Work Stream 3 - SSSOM component

### 3a - SSSOM component

- [ ] Create `src/templates/robot_sssom.tsv` with appropriate headers and one proof-of-concept row per annotation type
- [ ] Register `sssom.ofn` as a component in `genepio-odk.yaml` (with `use_template: TRUE`)
- [ ] Define which SSSOM mapping predicates to use for internal GENEPIO replacement mappings
- [ ] Add the deprecation-linkage overlay for externally imported terms (#103)
- [ ] Decide whether and how to use `dcterms:replaces` (#126) and log it in `decisions.tsv`
- [ ] Verify `sssom.ofn` builds correctly (`sh run.sh make IMP=false PAT=false MIR=false`)

### 3b - Migrate `term_mapping.owl` content into the SSSOM component

- [ ] Migrate applicable content from `term_mapping.owl` (after Work Stream 2 audit)

---

## Work Stream 4 - External import management

### 4a - Split ENVO and MONDO out of the general external import

- [ ] Create `src/ontology/imports/envo_ontofox.txt` and extract ENVO entries from `general_ontofox.txt`
- [ ] Create `src/ontology/imports/mondo_ontofox.txt` and extract MONDO entries from `general_ontofox.txt`
- [ ] Register `envo` and `mondo` as external import products in `genepio-odk.yaml`
- [ ] Update the external import declarations in `genepio-edit.ofn` and `catalog-v001.xml` for ENVO and MONDO
- [ ] Verify full external import refresh (`sh run.sh make all_imports`)

### 4b - Add the NCBO external import

- [ ] Decide: NCBO as its own external import file or added to general - log in `decisions.tsv`
- [ ] Add NCBO external import accordingly, with its declarations in `genepio-edit.ofn` and `catalog-v001.xml`
- [ ] Verify the external import refresh again (`sh run.sh make all_imports`)

### 4c - Document OntoFox-managed vs ODK-managed external imports

- [ ] Document why each external import is OntoFox-managed or ODK-managed, from the GenEpiO wiki


### 4d - Make the imports PURL serve current external imports

- [ ] Read `genepio:SNAP-002` (`dev/evidence-snapshots/2026-12-22-imports-purl-serves-stale-root-copies.md`) for the full picture: what the PURL serves, the five stale copies, and the proposed check
- [ ] Decide what `/obo/genepio/imports/` should serve (the build's copies, release copies, or a redirect change requested upstream) and log it in `decisions.tsv`
- [ ] Bring the repository-root `imports/` copies of the five declared external imports in line with that decision
- [ ] Add a CI check that each declared external import's PURL target matches its catalog target
- [ ] Update `genepio:SNAP-002` (status, Status note and "After") once this is done

---

## Work Stream 5 - Geographical component setup

### 5a - Geographical component

- [ ] Create `geographical.ofn` and register it in `genepio-odk.yaml`
- [ ] Create `robot_sssom_geoname.tsv` and `robot_sssom_wikidata.tsv` with proof-of-concept rows, from the `sssom_geoname` and `sssom_wikidata` tabs
- [ ] Fix the components README entries for the geographical templates and remove `robot_geographical.tsv`
- [ ] Verify the build, with `gazetteer.ofn` and `gaz_insdc_mapping.ofn` unchanged

---

## Work Stream 6 - Information resources

### 6a - READMEs and naming check

- [ ] Update the components and templates READMEs with links to the TSV files and workbook tabs
- [ ] Check README names against D004 and the actual files

### 6b - Pipeline manifest and diagrams

- [ ] Draw the overview diagrams (Mermaid): a high-level diagram plus a detailed one per component
- [ ] Draft `dev/pipeline/pipeline.yaml` from the repository evidence, marking inferred items `unverified`
- [ ] Review the manifest and add the external entities (`source: human`)
- [ ] Verify what each release file contains (count terms by ID prefix with ROBOT) and the README claims about `/imports/` and `genepio-merged.owl`
- [ ] Generate the context, build pipeline and release scope Mermaid views
- [ ] Add a script to regenerate the views and a CI check for build targets missing from the manifest

### 6c - Finalize the manifest, diagrams and READMEs

- [ ] Finalize the manifest and views after Work Streams 1–5

---

## Work Stream 7 - Foundation review

### 7a - Foundation review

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
