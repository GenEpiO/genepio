# GenEpiO Roadmap

**Status:** proposed. To be harmonized with Charlie's roadmap draft, then presented at the team roadmapping session and used to set up GitHub milestones and issues (D022). Nothing here assigns work.

**Scope:** the zoomed-out picture of all three phases, how they map to GitHub milestones, and where each issue reviewed in the meeting fits. Phase 1 in detail is in `phase-1-plan.md`, and its proposed issues in executable order are in `phase-1-issues.md`.

The roadmap has three phases: restructuring the repository, defining the protocols from real use, and streamlining them. Each phase is one GitHub milestone, named for its objective. Placements marked *(placement proposed)* are open for harmonization.

Sources: the 2026-12-22 internal planning meeting (transcript not committed, D011), issue #139 and the issues reviewed in that meeting. Design record: `dev/superpowers/specs/2026-12-22-restructuring-roadmap-design.md`.

---

## Phase 1 - Restructuring: an operational templates + components pipeline

Get the templates + components pipeline operational end to end (D012), without losing published content (D013). Details are in `phase-1-plan.md`; issues, dependencies and suggested branches are in `phase-1-issues.md`.

1. Work Stream 1 - Curation workbooks and templates
2. Work Stream 2 - Orphaned and stale files
3. Work Stream 3 - SSSOM component
4. Work Stream 4 - External import management
5. Work Stream 5 - Geographical component setup
6. Work Stream 6 - Information resources
7. Work Stream 7 - Foundation review (one-time; models the routine audits in phase 2)

Cross-cutting: the Published Content Preservation Check, built before the first merge of Work Streams 1–5.

Found during planning: the `/obo/genepio/imports/` PURL serves older copies of the external imports than the build uses (`genepio:SNAP-002`); Work Stream 4 resolves it in issue `4d`, and Work Stream 2's clean-up of the root `imports/` folder waits for it.

## Phase 2 - Protocols: curation protocols defined from real use

Curate with the new structure, record what does not work or what we don't like, and define the protocols from real use. These protocols have changed a lot, so this is the first time they are clearly defined for the new structure.

- **Protocol format.** Every protocol, for documentation and training alike (ontology curation and development, specification curation and development), has a detailed step-by-step version and a quick-reference version at the top, for people who have done it before and just need a refresher. Protocol pages include a "relevant file structure" section showing which files the protocol touches and which are editable (the format already used on some wiki pages, which newer team members found helpful).
- **Protocols milestone** gathering the protocol issues, including a deprecation protocol and the SSSOM explainer (#146: link to the SSSOM website, explain concisely how to make the sheet and what the pieces mean, with screenshots).
- **Contributing guide** for GENEPIO (the repository has a copy based on FoodOn's `CONTRIBUTING.md`; existing issue, number to be identified), with a copy on the wiki or manual: who can request a term and how terms are added. Concepts can be drafted earlier, but it needs the restructuring in place.
- **Wiki page structure** standardized (overview, relevant file structure, quick reference, detailed steps).
- **Training:** a new curator can work on one branch template (for example drafting definitions and finding definition sources for new sequencing instruments) as a training exercise; recorded sessions show the protocols in use.
- **Routine team audits** every 3–6 months, modeled on the foundation review (Work Stream 7), for example as a dev-meeting sprint; outcomes are logged in the decision log even when nothing changes (D017). Checkpoints line up with curation status levels, and more statuses can be added if needed.
- **Stale issue triage** at OC/OR: close issues that no longer apply. *(placement proposed)*
- **#167** curation status `example to be eventually removed` (IAO:0000002) on the value specification branch, to signal not to reuse those classes: a good first trial of extracting a branch into a template, since the status can be added at the same time. Alongside it, the wider question of an "archival" status for external terms GENEPIO no longer uses but cannot deprecate (they are not ours to annotate): look for existing guidance and possibly raise a request or discussion with IAO. *(placement proposed)*
- **#140** user definition guidance annotation property, so that guidance appears with other UI metadata on lookup services (for example OLS) rather than in comments: after the restructuring, but a priority within the next couple of months, since it decides how specification-specific annotations are applied. *(placement proposed)*

## Phase 3 - Streamlining: easier, more automated curation

Added once the protocols are in use: the refinements that make curation easier.

- **External imports:** convert OntoFox external imports to ODK-managed ones without losing the intermediate classes the branches need, possibly as its own workflow step, planned with Damion (D018); external import file clean-up and removal of commented-out entries (#125); OWL → OFN for external import files and possibly other intermediate files (#101; overlaps #125); a human-readable way to manage external import files (for example from TSVs or sheets in the browser) rather than only PURLs.
- **The `rdf:type` annotation** brought in as an annotation through the general external import (Damion's issue; existing issue, number to be identified): debug which source brings it in and block it. *(placement proposed)*
- **Workbooks:** the build pulls templates directly from the workbook tabs (a connection to ask Anoosha about).
- **SSSOM synonymy:** manage synonymy in SSSOM, with SKOS and OMO synonym annotations and updated ROBOT curation templates (#84).
- **Controlled data entry** so curators cannot accidentally enter the wrong relationship (Damion's feature exploration).
- **READMEs generated** from a tracking file rather than maintained by hand.
- **Documentation site:** documentation possibly moved to a Markdown-managed site, with AI help to derive quick references and file-structure sections from long-form protocols (ties into D008).
- **Geographical content:** fill and map GeoNames and Wikidata content, then replace GAZ (after stakeholder discussion); decide whether `gazetteer.ofn` and `gaz_insdc_mapping.ofn` merge into `geographical.ofn`. Related #139 idea: a checker that finds `replaces` values and suggests the now preferred option (for example GAZ picklist recommendations to use the Wikidata labels).
- **Templates:** merge the `robot_spec_merge.tsv` values, or move them into branch templates meaningful to GENEPIO; further per-ontology temp templates if one ontology grows large within general.
- **Branch templates** (#139 notes): individual branch tables could have their own ID range, as FoodOn does; a SPARQL query to get branch slims into the configuration.
- **#104** clean up unused annotation properties. *(placement proposed)*

## Later and ongoing issue work

Not yet placed in a phase, so no milestone until they are.

- **#131** deduplicate and merge relevant specification terms: check what an earlier merged pull request already did before continuing. *(placement proposed)*
- **Instance audit** (existing issue, number to be identified), including how multi-valued fields such as "diagnostic PCR value 1/2/3" are handled; related to the LinkML model work. *(placement proposed)*
- **NCIT review parent issue** (to create), grouping the NCIT-related issues (branch definitions, anatomical structure, system and substance branches). *(placement proposed)*
- **#114** monthly GENEPIO community meetings: need the restructuring and the contributing workflow first, then give others a way to contribute.

## Outside this roadmap

Noted for context; not GitHub work in this repository:

- A GenEpiO manuscript: the restructuring, how the systems were adapted beyond ODK, the curation protocols, resources and AI agents. Evidence Snapshots and the overview diagrams feed it; the diagrams are polished for the manuscript and the website.
- Example knowledge graphs built from GENEPIO, including a small proof of concept on the environmental side.
- The import checker, which belongs to the specification work in another repository.

---

## GitHub structure (proposed)

- **Milestones are the phases** (D022), each named for the objective it works towards: "Phase 1 - Restructuring: an operational templates + components pipeline", "Phase 2 - Protocols: curation protocols defined from real use", "Phase 3 - Streamlining: easier, more automated curation". Items in "Later" get a milestone when they are placed.
- **One overarching issue per milestone** tracks it and links its issues with their dependencies. For Phase 1 this is #139, or a new issue that links #139 for context (Charlie's call; add comments to #139 rather than edit the original).
- **An issue is a unit of work,** roughly one branch or sub-branch and one pull request, with its tasks as a checklist in the description. Whoever takes the issue can turn a task into a sub-issue when it grows, case by case.
- **Blocked by vs sub-issue:** "blocked by" means the issue cannot be done until the other is done, without being part of it; if it suddenly becomes a priority, the blocker is visible. A sub-issue is part of its parent's work.
- **Existing issues** are linked into the issue they belong to; duplicates are closed with a pointer to the issue that replaces them.
- **Assignment issues:** when new people join, an issue per person can group the issues assigned to them, instead of assigning many small issues.
- **GitHub Project:** a roadmap Project for GenEpiO in the GenEpiO organization, separate from the lab's larger project so other priorities are not mixed in, if the repository owners grant the permissions. It would also be a proof of concept of this way of working.
- **Branches:** suggested names follow the team convention `{user}-{tag}-{context}` (wiki "Branch & Commit Tags"), as in `phase-1-issues.md`.
- **Future planning:** planning meetings can be transcribed and the milestones pulled out of the transcript in the same way, so this setup can be repeated.

## Issues reviewed in the 2026-12-22 meeting

| issue | title | where it goes |
|---|---|---|
| #139 | Restructuring GENEPIO files and clean-up | Phase 1 overarching issue `P1`, or linked from a new one (Charlie's call). Its last task, "Convert external imports from ofn to owl", has the direction reversed: it should read OWL → OFN (#101), and belongs in phase 3 |
| #142 | Clean-up `term_mapping.owl` | Phase 1, issue `2a`, then `3b` |
| #144 | Clean-up `genepio-merged.owl` | Phase 1, issue `2b` |
| #103 | SSSOM-Import-Overlay | Phase 1, issue `3a` (deprecation-linkage overlay) |
| #126 | discuss adding "dcterms:replaces" | Phase 1, issue `3a` (decision) |
| #146 | Make SSSOM explainer for NCIT SSSOM | Phase 2, protocols |
| #167 | New curation status and apply to value specification branch | Phase 2 *(placement proposed)* |
| #140 | New annotation property: `user definition guidance` | Phase 2 *(placement proposed)* |
| #84 | skos annotations & SSSOM file | Phase 3 |
| #125 | import file clean-up | Phase 3 |
| #101 | Change import files from `owl` to `ofn` | Phase 3; overlaps #125, so merge or close with a pointer |
| #104 | Cleanup unused annotation properties | Phase 3 *(placement proposed)* |
| #131 | Deduplicate and merge relevant specification terms | Later *(placement proposed)* |
| #114 | GENEPIO Community Meeting | Later |
| contributing guidance (number to be identified) | GENEPIO contributing guide | Phase 2 |
| `rdf:type` annotation via the general external import (number to be identified) | - | Phase 3 *(placement proposed)* |
| instance audit (number to be identified) | - | Later *(placement proposed)* |
| NCIT-related issues (numbers to be identified) | - | Later, under a new NCIT review parent issue |

#110 (ODK 1.6 update) and #63 (readme update) were closed during the meeting.
