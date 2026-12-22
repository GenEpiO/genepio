<!-- version: 1.0.0 | updated: 2026-12-15 -->
# Hand-off: GenEpiO repo restructuring

**Last updated:** 2026-12-22 | **Commit:** `ad0c99f` | **Pending commit:** `no`
**Branch:** `rhi-refactor-templates-components`
**Active design / plan:** `dev/superpowers/plans/2026-12-22-restructuring-foundation.md`
**Current stage:** `Foundation PR ready: coordination docs, kit session workflow, dev/ docs split`

## Objective Status
- Tests: `ontology QC not run on this branch (no build pipeline changes); decision-log checker: 10 rows, 0 errors, 0 warnings`
- Quality / strict gates: `N/A`
- Open Evidence Snapshots (`detected` / `fixed`): `genepio:SNAP-001 (fixed; proposed CI check for off-nav files in docs/ not built)`
- Decision log: latest `D010`, open `2` (D008 documentation channels, D010 AI-use policy; both Work Stream 5)

## Stage Checklist
- [x] Planning docs (`dev/restructure/plan.md`, `todo.md`) and decision log seeded (D001–D005)
- [x] decision-log and evidence-snapshots skills installed
- [x] warm-up / wrap-up / sync-workflow and HANDOFF template adopted from agentic-dev-kit (`953cc21`, D009)
- [x] Internal docs moved from `docs/` to `dev/`; READMEs explain the folders (`899a1bb`, `ad0c99f`, D006, D007)
- [ ] Foundation PR opened and merged to `master`
- [ ] Work Streams 1–4 started on their own branches (see `dev/restructure/todo.md`)

## Next 1–3 Actions (Start Here)
1. Commit this wrap-up (`dev/HANDOFF.md`, `dev/restructure/decisions.tsv`, `dev/evidence-snapshots/`) in GitHub Desktop and push.
2. Open the foundation PR from `rhi-refactor-templates-components` to `master`.
3. Start Work Streams 1–4 on their own branches (`dev/restructure/todo.md`); Work Stream 5 now also covers documentation channels (D008) and the AI-use policy (D010, reviewing D009).

## Recent Session Notes (keep last 3–5 only)
- **2026-12-22:** Installed evidence-snapshots skill (`b857cb3`) and adopted the kit's warm-up, wrap-up, sync-workflow and HANDOFF template (`953cc21`); manifest has `check_on_startup: false`, update-check script and kit-report skill marked skipped (KR-001 on missing roll-up templates submitted to the kit). Found that the ODK MkDocs site publishes every file in `docs/` (genepio:SNAP-001), so internal docs moved to `dev/` (D006, superseding D001; `899a1bb`); Pages site left running, unlinked (D007). Claude never commits; drafted commit messages end with `Co-Authored-By: Claude Code (<model>)` (D009, repo-wide; to be reviewed with the AI-use policy, D010). All three pushed commits credit Claude (`953cc21` and `ad0c99f` as `Claude Opus 5.5`, without "Claude Code").
