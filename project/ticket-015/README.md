# Ticket 015: Update project.sh manifest id to wellmanifest.gui

- **ID**: ticket-015
- **Owner**: agent:antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-26

## Goal and scope

Align `project.sh` manifest id check with `dsl-manifest.json` migrated in `ticket-014` (`wellmanifest/gui` -> `wellmanifest.gui`).

## Acceptance criteria

- [x] AC-01: `./project.sh check` passes cleanly.
- [x] AC-02: `./project/governance-check.sh` reports `GOV-PASS (0 errors, 0 warnings)`.
