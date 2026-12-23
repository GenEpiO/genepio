---
id: genepio:SNAP-002
date: 2026-12-22
status: detected
status_date: 2026-12-22
title: The imports PURL serves stale copies from a root folder the build no longer uses
category: integration
guardrail_type: [automated-check, documentation]
reusable_for: [deliverable-report, training-exercise]
audience: [developers, data-curators, stakeholders]
related_commit: 2f64f6b
---

# genepio:SNAP-002: The imports PURL serves stale copies from a root folder the build no longer uses

> **Status note:** Nothing is fixed yet. The fix is planned as issue `4d` ("Make the imports PURL serve current external imports", Work Stream 4) in `dev/restructure/phase-1-issues.md`: decide what the PURL should serve, bring the root copies in line, and add the check below, which is proposed, not built. Issue `2b` (Work Stream 2) is blocked by `4d`, so nothing in the repository-root `imports/` folder is moved or deleted first. When `4d` is done, update this snapshot's status, this note and the "After" section.

## Value Statement
> GenEpiO's external import modules have two copies in the repository: the ones the build uses, refreshed in 2026, and older ones in a root folder that the project's permanent web addresses still point to. Anyone resolving those addresses outside the build gets modules two to five years out of date, and deleting the root folder as "orphaned" would break the addresses outright. This was caught while planning the clean-up, before any file was removed.

## The "Before" (Vulnerability)
- **What happened:** `genepio-edit.ofn` declares its external imports by PURL, for example `Import(<http://purl.obolibrary.org/obo/genepio/imports/obi_import.owl>)`. During the build, `src/ontology/catalog-v001.xml` maps those IRIs to the local `src/ontology/imports/` files. Outside the build, the OBO PURL configuration (`config/genepio.yml` in the OBOFoundry `purl.obolibrary.org` repository) redirects `/obo/genepio/imports/` to the repository-root `imports/` folder on `master`. That folder holds 31 older files. All five external imports the edit file declares differ between the two folders, and the root copies are older: `ro_import.owl` (last changed 2021-05-24, against 2026-05-18 for the build copy), `obi_import.owl` (2023-06-21 against 2026-05-18), `chebi_import.owl` (2022-11-22 against 2026-04-01), `ncbitaxon_import.owl` (2023-01-23 against 2026-01-30), `general_import.owl` (2023-08-19 against 2026-05-16).
- **Why it was non-obvious:** Builds and released files look correct: the catalog hides the PURL during the build, and the released `genepio.owl` is merged, with no import declarations. The root `imports/` folder looks orphaned, since nothing in the ODK build refers to it, and the restructuring plan was about to audit "orphaned" import files. The redirect lives in another organization's repository.
- **Impact if uncaught:** Tools that open `genepio-edit.ofn`, or any GENEPIO file still carrying import declarations, without the catalog (for example Protégé without the catalog file, or a script resolving IRIs) silently load stale external import modules. Deleting or moving the root folder during the clean-up would turn those PURLs into broken links, including for older GENEPIO releases that may import them.

## Turning Point & Root Cause
- **How it was caught:** While planning the orphaned-file audit, Claude Code checked the OBO PURL configuration for GENEPIO before proposing deletions, found the `/imports/` redirect, then compared the root copies with `src/ontology/imports/` file by file.
- **Root cause:** The repository moved to the ODK layout, which keeps external import modules under `src/ontology/imports/`, but the PURL redirect, and the root copies it serves, were never updated to match.

## The "After" (Guardrail)
- **What changed:** Nothing in the ontology or the redirect yet. Issue `4d` (Work Stream 4) owns the fix, and its first task is to read this snapshot. Issue `2b` ("Orphaned and stale files") is blocked by `4d` and has the task "Check what resolves through the `/obo/genepio/imports/` PURL and how the repository-root `imports/` folder relates to the current external imports, before changing it", and the plan forbids deleting or moving anything there before that check (`dev/restructure/phase-1-plan.md`, Work Stream 2). The pipeline manifest planned in issue `6b` lists the OBO PURLs as external entities.
- **Ongoing protection:** **(proposed, not built)** A CI check, for example a script in `src/scripts/` run from `.github/workflows/qc.yml`, that reads every `Import(<http://purl.obolibrary.org/obo/genepio/imports/...>)` declaration in `genepio-edit.ofn` and fails if the file the PURL would serve (under the redirect target) is missing or differs from the file the catalog maps it to. A decision (logged in `decisions.tsv`) is also needed on what the PURL should serve: the build's copies, a release copy, or a redirect change requested upstream.

## Sanitized Artifact

**Triggering input / broken state:**
```text
# genepio-edit.ofn
Import(<http://purl.obolibrary.org/obo/genepio/imports/obi_import.owl>)

# src/ontology/catalog-v001.xml (used only by the build)
<uri name="http://purl.obolibrary.org/obo/genepio/imports/obi_import.owl" uri="imports/obi_import.owl"/>
  -> src/ontology/imports/obi_import.owl   (refreshed 2026-05-18)

# OBO PURL redirect (used by everyone else)
/obo/genepio/imports/  ->  https://raw.githubusercontent.com/GenEpiO/genepio/master/imports/
  -> imports/obi_import.owl                (last changed 2023-06-21)
```

**Expected guardrail output:**
```text
FAIL obi_import.owl: PURL target imports/obi_import.owl differs from catalog target src/ontology/imports/obi_import.owl
FAIL ro_import.owl: PURL target imports/ro_import.owl differs from catalog target src/ontology/imports/ro_import.owl
ok   (not checked) imports/covid_slim.owl: not declared in genepio-edit.ofn
```

**Training question:**
A file in the repository is not referenced anywhere in the build. What else should you check before deciding it is safe to delete?
