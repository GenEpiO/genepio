---
id: genepio:SNAP-003
date: 2026-12-22
status: fixed
status_date: 2026-12-22
title: CLAUDE.md described component files that do not exist
category: workflow-gap
guardrail_type: [automated-check, documentation]
reusable_for: [training-exercise]
audience: [developers, data-curators]
related_commit: be46af9
---

# genepio:SNAP-003: CLAUDE.md described component files that do not exist

> **Status note:** The description was corrected in `be46af9`. Nothing automated stops `CLAUDE.md` drifting from the repository again; the check below is proposed, not built. Issue `6a` (README naming check) and the pipeline manifest CI check in `6b` cover the READMEs and build targets, not `CLAUDE.md`.

## Value Statement
> The instructions file that guides Claude Code in this repository listed four component files that do not exist. An assistant or contributor following it could have searched for, edited or even created the wrong files. It was caught by an independent reviewer reading the repository, and corrected.

## The "Before" (Vulnerability)
- **What happened:** The "Source files" section of `CLAUDE.md` described `src/ontology/components/*.ofn` as including `specification_field.ofn`, `specification_enum.ofn`, `specification_mint.ofn` and `temporary_mint.ofn`. No such files exist: those names are ROBOT template TSVs in `src/templates/` (`specification_field.tsv` and so on), which together build one component, `specification.owl` (`genepio-odk.yaml`, `templates:` under `specification.owl`).
- **Why it was non-obvious:** The names are plausible and close to real files, `CLAUDE.md` is read as authoritative, and nothing checks it against the file tree.
- **Impact if uncaught:** Claude Code (which loads `CLAUDE.md` at the start of every session) and new contributors would be pointed at non-existent files when editing specification content, and could create stray `.ofn` files or edit the wrong layer instead of the templates.

## Turning Point & Root Cause
- **How it was caught:** A fresh reviewer subagent, asked to check the restructuring design against the repository before planning, listed the four missing files.
- **Root cause:** The description was written when the specification content was expected to become separate components; the files were later built as templates feeding a single `specification.owl`, and `CLAUDE.md` was not updated.

## The "After" (Guardrail)
- **What changed:** `CLAUDE.md` now lists the real components (`gazetteer.ofn`, `gaz_insdc_mapping.ofn`, `deprecation.ofn`, `hardcoded.ofn`, `specification.owl`) and says which templates build `specification.owl` (commit `be46af9`). The foundation review (issue `7a`) includes checking that the READMEs are up to date.
- **Ongoing protection:** **(proposed, not built)** A small check, for example a script in `src/scripts/` run in `.github/workflows/qc.yml`, that extracts every backticked repository path from `CLAUDE.md` and the READMEs and fails when a named file or folder does not exist (allowing an explicit list of planned, not-yet-created files).

## Sanitized Artifact

**Triggering input / broken state:**
```text
# CLAUDE.md (before)
- `src/ontology/components/*.ofn` — Modular component files imported into the main edit file:
  - `specification_field.ofn`, `specification_enum.ofn`, `specification_mint.ofn` — Data standard term definitions

# repository
src/ontology/components/: deprecation.ofn  gaz_insdc_mapping.ofn  gazetteer.ofn  hardcoded.ofn  specification.owl
src/templates/:           specification_field.tsv  specification_enum.tsv  specification_mint.tsv  ...
```

**Expected guardrail output:**
```text
FAIL CLAUDE.md: `src/ontology/components/specification_field.ofn` does not exist
FAIL CLAUDE.md: `src/ontology/components/specification_mint.ofn` does not exist
ok   CLAUDE.md: `src/ontology/components/gazetteer.ofn` exists
ok   CLAUDE.md: `src/ontology/components/sssom.ofn` listed as planned
```

**Training question:**
Why can an instructions file for an AI assistant need the same kind of checking as code, and what is the cheapest check that would have caught this?
