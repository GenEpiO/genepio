<!-- version: 1.0.0 | updated: 2026-12-15 -->
# Hand-off: GenEpiO repo restructuring

**Last updated:** 2026-12-22 | **Commit:** `be46af9` | **Pending commit:** `no`
**Branch:** `rhi-refactor-templates-components`
**Active design / plan:** `dev/superpowers/specs/2026-12-22-restructuring-roadmap-design.md` (with two amendment sections), `dev/superpowers/plans/2026-12-22-restructuring-roadmap.md`
**Current stage:** `Restructuring plan and roadmap committed (proposed); harmonize with Charlie's roadmap next`

## Objective Status
- Tests: `ontology QC not run on this branch (no build pipeline changes); decision-log checker: 22 rows, 0 errors, 0 warnings`
- Quality / strict gates: `N/A`
- Open Evidence Snapshots (`detected` / `fixed`): `genepio:SNAP-001 (fixed; CI check for off-nav files in docs/ not built)`, `genepio:SNAP-002 (detected; imports PURL serves stale root imports/ copies; fix planned as issue 4d)`, `genepio:SNAP-003 (fixed; no check of CLAUDE.md paths)`
- Decision log: latest `D022`, open `2` (D008 documentation channels, D010 AI-use policy; both Work Stream 7), proposed `9` (D012–D014, D017–D022, awaiting harmonization), withdrawn `2` (D015, D016)

## Stage Checklist
- [x] Planning docs (the original restructuring plan and to-do list in `dev/restructure/`) and decision log seeded (D001–D005)
- [x] decision-log and evidence-snapshots skills installed
- [x] warm-up / wrap-up / sync-workflow and HANDOFF template adopted from agentic-dev-kit (`953cc21`, D009)
- [x] Internal docs moved from `docs/` to `dev/`; READMEs explain the folders (`899a1bb`, `ad0c99f`, D006, D007)
- [x] Restructuring plan and roadmap from the 2026-12-22 meeting (`498c1ee`, `2f64f6b`, `be46af9`): `roadmap.md`, `phase-1-plan.md`, `phase-1-issues.md`, `phase-1-todo.md`
- [ ] Plan harmonized with Charlie's roadmap; proposed decisions decided or revised
- [ ] Foundation PR opened and merged to `master`
- [ ] GitHub milestones and Phase 1 issues created from `phase-1-issues.md`
- [ ] Work Streams 1–7 started on their own branches (`{user}-restructure-ws<N>-<topic>`)

## Next 1–3 Actions (Start Here)
1. Harmonize `dev/restructure/roadmap.md`, `phase-1-plan.md` and `phase-1-issues.md` with Charlie's roadmap draft; decide whether `phase-1-issues.md` merges into `phase-1-plan.md`; then mark D012–D014 and D017–D022 decided (decision-log Rule 6) or revise them. Placements marked *(placement proposed)* in `roadmap.md` are open.
2. Open the foundation PR from `rhi-refactor-templates-components` to `master` (before or after action 1, as the user prefers).
3. After harmonization, create the three phase milestones and the Phase 1 issues from `phase-1-issues.md` (#139 as the overarching issue or replaced: Charlie's call). genepio:SNAP-002 links two streams: issue `4d` (Work Stream 4) decides what the `/obo/genepio/imports/` PURL serves and fixes the stale root copies (all five declared external imports differ from `src/ontology/imports/`), and issue `2b` (Work Stream 2) is blocked by `4d` before touching the root `imports/` folder; `4d`'s first task is to read the snapshot. Work Stream 6's pipeline diagrams have more ideas to add.

## Recent Session Notes (keep last 3–5 only)
- **2026-12-22 (b):** Brainstormed the plan and roadmap from the 2026-12-22 meeting transcript (kept outside the repo, D011), then revised them over three reviews. Foundational test (D012); no-loss Published Content Preservation Check (issue `X1`, D013); new standardized workbooks (D014); seven streams renumbered in order of work, old Work Stream 5 is now 7 (D021, notes on D008–D010); milestones are the phases named for their objectives, issues are PR-sized with task checklists (D022; D015, D016 withdrawn); reserved terms "slot" and external vs internal import added to `CLAUDE.md` (D020). Snapshots: SNAP-002 (the imports PURL points at stale root copies, found before the orphan clean-up could delete them; new issue `4d` in Work Stream 4, which blocks `2b`) and SNAP-003 (`CLAUDE.md` listed non-existent component files; fixed in `be46af9`).
- **2026-12-22 (a):** Installed evidence-snapshots skill (`b857cb3`) and adopted the kit's warm-up, wrap-up, sync-workflow and HANDOFF template (`953cc21`). Internal docs moved to `dev/` (D006, genepio:SNAP-001; `899a1bb`); Pages site left running, unlinked (D007); meeting transcripts never committed (D011, `d4ca862`). Claude never commits; drafted commit messages end with `Co-Authored-By: Claude Code (<model>)` (D009).
