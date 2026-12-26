# Ticket 013: Own dsl-manifest.json in integration workstream

- **ID**: ticket-013
- **Owner**: agent:antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-26

## Goal and scope

Assign `dsl-manifest.json`, `examples/**`, and `spec/**` to `coordination.workstreams.integration.ownedPaths` in `.governance/manifest.json` so the DSL manifest can be migrated to `wellmanifest.dsl/manifest/v1` through a governed ticket.

## Acceptance criteria

- [x] AC-01: `.governance/manifest.json` assigns `dsl-manifest.json`, `examples/**`, and `spec/**` to `integration`.
- [x] AC-02: `./project/governance-check.sh` reports `GOV-PASS (0 errors, 0 warnings)`.
