# GenEpiO Repo Restructuring Plan

GenEpiO has migrated to ODK v1.6.1 and is transitioning from manual curation workflows to a templates + components model. This document describes the five work streams that make up the restructuring, the motivation for each, and what branch handles what. Decisions made during this process are recorded in `docs/restructure/decisions.tsv`.

---

## Work Stream 1 — Template and Component Migration

**What:** The current template files in `src/templates/` use ad hoc names (`specification.tsv`, `temporary_mint.tsv`, etc.). These need to be renamed to the standard `robot_{category}_{name}.tsv` convention and their corresponding entries in `genepio-odk.yaml` updated to match. New component slots (`planned_obsolescence.ofn`) need to be wired in. The Google Sheets curation workbook tab names must also be aligned — specifically, the `temp_mint` tab needs to be renamed `temp_general`.

**Why:** Consistent naming ties each template file to its Google Sheets source tab and makes the category of a file obvious at a glance. The build pipeline (`genepio-odk.yaml`) references template files by name, so mismatches break the build.

**Branch:** TBD

---

## Work Stream 2 — Orphaned File Audit

**What:** Three files in `src/ontology/imports/` are not imported anywhere in `genepio-edit.ofn` and have no active build role: `term_mapping.owl`, `mapping_import.owl`, and `model_import.owl`. Each needs a content review followed by a decision to integrate, archive, or delete. `term_mapping.owl` is the highest priority — it has 104 annotation assertions from an older Protégé workspace and may contain mappings worth preserving. A report to Damion is the first step before any changes are made.

**Why:** Orphaned files accumulate silently and confuse contributors about what is canonical. Cleaning them up reduces maintenance surface and makes the import structure legible.

**Branch:** TBD

---

## Work Stream 3 — SSSOM Component

**What:** Create `src/templates/robot_sssom.tsv`, which generates `src/ontology/components/sssom.ofn` via ROBOT template. This component addresses three scenarios not currently handled: (a) cross-ontology term mappings currently stranded in `term_mapping.owl` (after the orphan audit), (b) GENEPIO-internal replacement mappings for non-OBOF-compatible terms that cannot be formally deprecated, and (c) deprecation linkage for imported terms whose upstream deprecation pathways are not pulled in by MIREOT — users holding old IRIs can follow these mappings to find current replacements.

**Why:** The current ontology has no structured place for replacement mappings that fall outside the standard `owl:deprecated` / `IAO:0100001` pathway. This creates a gap for users migrating from older versions of GENEPIO.

**Branch:** TBD

---

## Work Stream 4 — Import Management

**What:** `src/ontology/imports/general_ontofox.txt` currently contains 3196 lines mixing terms from roughly 15 ontologies, including 212 ENVO entries and 47 MONDO entries. ENVO and MONDO should each get their own ontofox files (`envo_ontofox.txt`, `mondo_ontofox.txt`) and be registered as separate import products in `genepio-odk.yaml`. A new NCBO import also needs to be added, either as its own file or appended to general. All changes require corresponding updates to `genepio-edit.ofn` and `catalog-v001.xml`.

**Why:** A single monolithic import file is hard to audit, slow to refresh selectively, and obscures which ontologies GENEPIO actually depends on. Separate files allow targeted refreshes and make dependency changes visible in PRs.

**Branch:** TBD

---

## Work Stream 5 — Final Team Review

**What:** After all execution branches are merged, the team should review the restructured repo and decide: (a) whether any components should be absorbed back into `genepio-edit.ofn`, and (b) whether any terms currently hardcoded in the main file should be extracted into templates or components. This is a deliberate checkpoint, not an open-ended task.

**Why:** The restructuring creates the machinery for modular curation, but whether the right terms are in the right places is a judgment call that benefits from seeing the whole picture after the dust settles.

**Timing:** Post-merge milestone — after Work Streams 1–4 are complete.

---

Decisions made during this restructuring are recorded in `docs/restructure/decisions.tsv`.
