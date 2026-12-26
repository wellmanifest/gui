# Ticket 014: Migrate dsl-manifest.json to wellmanifest.dsl/manifest/v1

- **ID**: ticket-014
- **Owner**: agent:antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-26

## Goal and scope

Preserve the legacy `grammar`/`autogrammar`/`testql` manifest verbatim at `spec/gui-dsl.v1.json` and migrate `dsl-manifest.json` to `wellmanifest.dsl/manifest/v1` pinned to `wellmanifest/dsl@c9b44856168e80a0738342d0551c0f2ff64012c2` (resolving all 23 `dsl_check.py` errors).

## Acceptance criteria

- [x] AC-01: Legacy manifest preserved verbatim at `spec/gui-dsl.v1.json`.
- [x] AC-02: `dsl_check.py validate`, `dsl_check.py standards`, and JSON Schema validation pass (`DSL-PASS`, `JSONSCHEMA_PASS`).
- [x] AC-03: `./scripts/validate.sh` and `./project/governance-check.sh` pass (`GOV-PASS`).
