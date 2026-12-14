# Ticket 008: Add schemas scripts and standard paths to application workstream in manifest.json (PLF-003)

- **ID**: ticket-008
- **Owner**: agent:antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-14

## Goal and scope

Expand `coordination.workstreams.application.ownedPaths` in `.governance/manifest.json` to include `schemas/**`, `scripts/**`, and `standard/**` (as tracked in `PLF-003`) so future GUI schema, validator, and standard updates can be delivered cleanly in `application` tickets.

## Acceptance criteria

- [x] AC-01: Scope is approved by a human owner (direct continuation request on PLF-003, 2026-12-14).
- [x] AC-02: `.governance/manifest.json` includes `schemas/**`, `scripts/**`, and `standard/**` in `application.ownedPaths`.
- [x] AC-03: `./project/governance-check.sh --actor agent --base d1b38face758a3affa9dc43eca469034403b26d9` and `./scripts/validate.sh` pass.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
