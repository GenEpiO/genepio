---
description: Check agentic-dev-kit for newer versions of .claude/ skills, commands, and templates, review CHANGELOG.md, and selectively sync updates for commit in GitHub Desktop.
argument-hint: "[component-name]"
---
<!-- version: 1.1.0 | updated: 2026-12-17 -->

Synchronize `.claude/` workflow components from `agentic-dev-kit` cleanly and transparently. **Never run `git commit` or `git push`**, and **never overwrite** project-owned files (`CLAUDE.md`, `README.md`, `HANDOFF.md`, `.claude/settings.json`, `.claude/settings.local.json`, existing `evidence-snapshots/`, or the kit reports folder (`Kit reports:` in `CLAUDE.md`)).

## Steps

1. **Check Git hygiene first:**
   - Run `git status --short` and `git branch --show-current`.
   - If the working tree has unrelated uncommitted changes, warn the user and recommend committing or switching to a clean branch (e.g., `chore/sync-agentic-dev-kit`) before modifying `.claude/`. Wait for confirmation before proceeding if dirty.

2. **Read local manifest & fetch upstream state:**
   - Read `.claude/workflow-manifest.json` (UTF-8) to get `template_raw_base_url`, `template_raw_manifest_url`, and installed component versions.
   - Fetch the upstream `workflow-manifest.json` and `CHANGELOG.md` from `template_raw_base_url` (read-only HTTP GET, using the raw-download method in step 4). If offline or unreachable, report the error clearly and stop.

3. **Compare versions & present changelog:**
   - Display a compact comparison table of every component that is newer or new upstream (`component`, `installed`, `upstream`, `updated`).
   - Components whose local manifest entry has `"skipped": true` (the user skipped them or kept their own copy) are listed in a separate group, "skipped locally; newer upstream", so the user can still opt in. Never pre-select them.
   - Components listed in the upstream manifest's `retired` section that are still in the local manifest's `components` (skipped or not) are listed in a group "retired upstream": component, what replaced it (`replaced_by`, if any), and which of its `files` exist locally. Never pre-select them.
   - If nothing is newer upstream, including skipped components, and nothing is retired upstream, report that and stop.
   - Show the relevant `CHANGELOG.md` entries covering the versions between installed and upstream.
   - If `$ARGUMENTS` names a specific component, highlight that one; otherwise ask the user which components to update (all or a subset) and wait for explicit approval.

4. **Apply approved updates only:**
   - For each approved component, download every file listed in its upstream `files` array from `template_raw_base_url` to the matching local path **byte-for-byte**:
     - Use a raw download, e.g. `curl -fsSL "<template_raw_base_url>/<path>" -o "<path>"`, or a short Python `urllib.request` script that writes the response bytes unchanged.
     - **Never** use a web-fetch/browse tool that summarizes or reformats page content, and never retype file contents by hand: synced files must match upstream exactly.
     - If any download fails, stop, report which file failed, and leave the manifest unchanged.
   - Never write to a path outside `.claude/`, and never to a project-owned file listed above, even if an upstream `files` array names one; report it to the user instead.
   - For each retired component the user approves for removal: delete only those of its listed `files` that are under `.claude/` and not project-owned (report any others instead), remove its entry from the local manifest's `components`, and, if its `replaced_by` component is not installed, offer to sync that one.
   - If `CHANGELOG.md` says a hook or setting changed, show the exact snippet to add to `.claude/settings.json` and ask before editing it.
   - Show a concise `git diff --stat` (and note any breaking/manual steps mentioned in `CHANGELOG.md`, such as optional `CLAUDE.md` additions — never edit `CLAUDE.md` automatically without asking).
   - Update the synced component entries in `.claude/workflow-manifest.json` (removing the `"skipped"` key from an entry when the user syncs that component) while preserving the local repo's `check_on_startup` setting and any repo-specific fields.

5. **Draft the GitHub Desktop commit message:**
   - Draft a ready-to-paste commit message following `CLAUDE.md` conventions:
     - **Summary:** `chore(workflow): sync agentic-dev-kit updates` (or name the single component + version, e.g., `chore(workflow): sync evidence-snapshots v1.1.0`)
     - **Description:** Bullet each updated component with `old -> new` version and link to `agentic-dev-kit` `CHANGELOG.md`.
   - Remind the user to review the diff in GitHub Desktop, commit, and open a PR if working on a collaborative repo.