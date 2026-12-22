# Evidence snapshots

This folder holds evidence snapshots: structured before-and-after records of bugs,
edge cases, and quality-control gaps found while developing GenEpiO.
They are written and maintained with the `evidence-snapshots` Claude Code skill
(`.claude/skills/evidence-snapshots/`), whose schema
(`references/snapshot-schema.md`) defines every field and section.

**Placement convention for this repo:** one folder for the whole repository, at
`dev/evidence-snapshots/` (GenEpiO is a single project; see `CLAUDE.md`).

**ID prefix for this folder:** `genepio`. Snapshots here are numbered
`genepio:SNAP-001`, `genepio:SNAP-002`, ...

- `INDEX.md` lists every snapshot here, with its status. Start there.
- `status` says whether a snapshot is still open (`detected`, `fixed`) or done
  (`guarded`, `wont-fix`).
- Snapshots can be edited by hand; keep the frontmatter vocabulary and the
  `INDEX.md` row in step.
