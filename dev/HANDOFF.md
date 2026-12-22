<!-- version: 1.0.0 | updated: 2026-12-15 -->
# Hand-off: GenEpiO repo restructuring

**Last updated:** 2026-12-22 | **Commit:** `b857cb3` | **Pending commit:** `yes`
**Branch:** `rhi-refactor-templates-components`
**Active design / plan:** `dev/superpowers/plans/2026-12-22-restructuring-foundation.md`
**Current stage:** `Foundation PR: coordination docs, agentic-dev-kit workflow tooling, dev/ docs split`

## Objective Status
- Tests: `ontology QC not run on this branch (no build pipeline changes); decision-log checker: 0 errors, 0 warnings`
- Quality / strict gates: `N/A`
- Open Evidence Snapshots (`detected` / `fixed`): `none (no evidence-snapshots/ folder yet)`
- Decision log: latest `D008`, open `1` (D008: documentation channels, Work Stream 5)

## Stage Checklist
- [x] Planning docs (`dev/restructure/plan.md`, `todo.md`) and decision log seeded (D001–D005)
- [x] decision-log and evidence-snapshots skills installed
- [ ] warm-up / wrap-up / sync-workflow and HANDOFF template adopted from agentic-dev-kit (pending commit)
- [ ] Internal docs moved from `docs/` to `dev/`; READMEs explain the folders (D006, D007; pending commit)
- [ ] Foundation PR opened and merged to `master`
- [ ] Work Streams 1–4 started on their own branches (see `dev/restructure/todo.md`)

## Next 1–3 Actions (Start Here)
1. Review and commit the pending changes in GitHub Desktop: kit workflow adoption (`.claude/commands/`, `.claude/templates/`, `.claude/workflow-manifest.json`) and the `docs/` to `dev/` move (check that GitHub Desktop shows `dev/restructure/` and `dev/superpowers/` as renames), plus `CLAUDE.md`, `README.md`, `docs/README.md`, `dev/README.md`.
2. Open the foundation PR from `rhi-refactor-templates-components` to `master`.
3. Start Work Streams 1–4 on their own branches (`dev/restructure/todo.md`).

## Recent Session Notes (keep last 3–5 only)
- **2026-12-22:** Installed evidence-snapshots skill (committed `b857cb3`). Adopted warm-up, wrap-up, sync-workflow and the HANDOFF template from agentic-dev-kit; manifest has `check_on_startup: false`, with the update-check script and kit-report skill marked skipped (KR-001 about missing roll-up templates was submitted to the kit). Claude no longer commits: commits go through GitHub Desktop. Then moved internal docs to `dev/` (D006, superseding D001) instead of excluding them from MkDocs (`mkdocs.yaml` back to unchanged); Pages site left running, unlinked (D007); its role vs the GitHub wiki, genepio.org and the lab patterns/manual is open (D008, Work Stream 5).
