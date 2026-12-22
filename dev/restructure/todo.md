# GenEpiO Restructuring — To-Do Tracker

Checklists for each work stream. See `plan.md` for context on each item. Log decisions in `decisions.tsv` before making structural changes.

---

## Work Stream 1 — Template and Component Migration

- [ ] Rename template files to `robot_{category}_{name}.tsv` convention
- [ ] Update `genepio-odk.yaml` template references to match new file names
- [ ] Rename Google Sheets `temp_mint` tab to `temp_general`
- [ ] Register `planned_obsolescence.ofn` in `genepio-odk.yaml`
- [ ] Confirm final set of templates and gSheet tab names with team
- [ ] Verify build passes after rename (`sh run.sh make IMP=false PAT=false MIR=false`)

---

## Work Stream 2 — Orphaned File Audit

- [ ] Generate a content report for `term_mapping.owl` (share with Damion before any changes)
- [ ] Review `mapping_import.owl` — determine: integrate, archive, or delete
- [ ] Review `model_import.owl` — determine: integrate, archive, or delete
- [ ] Scan `src/ontology/imports/` for any other unreferenced files
- [ ] Log each disposition decision in `decisions.tsv`

---

## Work Stream 3 — SSSOM Component

- [ ] Create `src/templates/robot_sssom.tsv` with appropriate headers and initial rows
- [ ] Register `sssom.ofn` as a component in `genepio-odk.yaml` (with `use_template: TRUE`)
- [ ] Define which SSSOM mapping predicates to use for internal GENEPIO replacement mappings
- [ ] Migrate applicable content from `term_mapping.owl` (after Work Stream 2 audit)
- [ ] Verify `sssom.ofn` builds correctly (`sh run.sh make IMP=false PAT=false MIR=false`)

---

## Work Stream 4 — Import Management

- [ ] Create `src/ontology/imports/envo_ontofox.txt` and extract ENVO entries from `general_ontofox.txt`
- [ ] Create `src/ontology/imports/mondo_ontofox.txt` and extract MONDO entries from `general_ontofox.txt`
- [ ] Register `envo` and `mondo` as import products in `genepio-odk.yaml`
- [ ] Decide: NCBO as its own import file or added to general — log in `decisions.tsv`
- [ ] Add NCBO import accordingly
- [ ] Update `genepio-edit.ofn` import declarations and `catalog-v001.xml`
- [ ] Verify full import refresh (`sh run.sh make all_imports`)

---

## Work Stream 5 — Final Team Review

- [ ] Schedule team review session after Work Streams 1–4 are merged
- [ ] Decide: which components (if any) should be absorbed back into `genepio-edit.ofn`
- [ ] Decide: which main-file terms (if any) should be extracted into templates or components
- [ ] Decide the role of each documentation channel together (D008): the ODK GitHub Pages site (keep, expand, or retire), the GitHub wiki, genepio.org, and the lab patterns/manual. See `plan.md` Work Stream 5 for the site's context
- [ ] Decide whether to adopt a formal AI-use policy (one-page policy, trailer choice, recording checks performed). See `plan.md` Work Stream 5
- [ ] Log outcomes in `decisions.tsv`
