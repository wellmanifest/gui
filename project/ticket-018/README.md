# Ticket 018: Add registry-frontend v1 schema and profile principles

- **ID**: ticket-018
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-29

## Goal and scope

`SESSION_EXECUTION_AUTHORIZATION`: User explicitly selected Track (a) to add
the `wellmanifest.gui/registry-frontend/v1` schema and profile principles in
`wellmanifest/gui` (`application` workstream).

Scope (repo-relative):
- `schemas/gui-registry-frontend.schema.json`: closed Draft 2020-12 schema for `wellmanifest.gui/registry-frontend/v1` (`authority: "propose-only"`, `grants_execution_authority: false`, `registryRefs`, `components`, `cascade`, `parityMatrix`).
- `standard/gui.standard.v1.json`: append `registry-driven-components`, `declarative-jsonl-cascade`, and `explicit-visual-parity` principles while keeping `version: 7` and `VERSION: 1.6.0`.
- `scripts/validate.sh`: assert presence and invariants of `schemas/gui-registry-frontend.schema.json` and the new principles.
- `tests/test_gui_page_and_schema.py`: validate positive FakturApp2 & Fabless fixtures and reject invalid authority, cascade scope, view states, and render mode.

## Acceptance criteria

- [x] AC-01: `schemas/gui-registry-frontend.schema.json` defines a closed propose-only schema aligned with `wellmanifest/registry` `ui-component`.
- [x] AC-02: Positive cross-domain fixtures pass and negative fixtures fail closed under Draft 2020-12 validation.
- [x] AC-03: `./project.sh check`, `pytest -q tests/test_gui_page_and_schema.py`, `./project/governance-check.sh`, and `wellman check` pass.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

<!-- ticket-radar:start -->
## Ticket Radar

Initial planned-scope estimate; advisory only, not execution or merge approval.

| Measure | Initial assessment |
| --- | --- |
| Impact score | 72/100 |
| Complexity | L |
| Estimated effort | 87 min |
| Planning budget | 30 min |
| Split recommended | yes |

Diagnostics: RADAR-ACCEPTANCE-MISSING, RADAR-BUDGET-EXCEEDED.
<!-- ticket-radar:end -->
