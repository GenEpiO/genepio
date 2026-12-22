# docs/: ODK documentation site source

This folder is the source of the documentation site that the Ontology Development Kit (ODK) set up for this repository. MkDocs builds it, using `mkdocs.yaml` at the repository root (site name, theme and navigation), and `.github/workflows/docs.yml` publishes the result on every push to `master`.

- `index.md`, `cite.md`, `contributing.md`: the site's main pages. `index.md` is meant to be edited by the ontology maintainer.
- `odk-workflows/`: ODK's standard how-to guides (editing, releases, imports, components, CI). They are generic ODK pages, not GenEpiO-specific documentation.
- `img/`: images used by the pages.

**Every file in this folder becomes a page of the documentation site**, including pages that are not in the `mkdocs.yaml` navigation. Internal working documents (plans, decisions, design notes, handoffs) belong in `dev/` instead; see `dev/README.md`, which also covers the open question of what role this site should play.

This README is not part of the site: MkDocs leaves out `README.md` when the same folder has an `index.md`.
