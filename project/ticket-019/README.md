# Ticket 019: Add registry-frontend examples and refresh dsl-manifest digests

- **ID**: ticket-019
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-29

## Goal and scope

`SESSION_EXECUTION_AUTHORIZATION`: User requested continuation from Atlas
r6.48 (`integration` workstream following PR #21 / `ticket-018`).

Scope (repo-relative):
- `examples/registry-frontend-fakturapp2.gui.json`: valid `wellmanifest.gui/registry-frontend/v1` example for FakturApp2 (`html`, `css-grid`, `pl`/`en`/`de`, `white`/`dark`, `propose-only`, `grants_execution_authority: false`).
- `examples/registry-frontend-fabless.gui.json`: valid `wellmanifest.gui/registry-frontend/v1` example for Fabless (`svg_document`, `svg`, `uri_process`, `propose-only`, `grants_execution_authority: false`).
- `dsl-manifest.json`: refresh SHA-256 digest of `standard/gui.standard.v1.json`, register `schemas/gui-registry-frontend.schema.json` and both new example artifacts with exact SHA-256 digests, and add both examples to `conformance.validExamples` while keeping `version: "1.6.0"`.

## Acceptance criteria

- [x] AC-01: Both new example files validate cleanly against `schemas/gui-registry-frontend.schema.json` under Draft 2020-12.
- [x] AC-02: Every `artifacts[]` entry in `dsl-manifest.json` matches its actual file SHA-256 on disk.
- [x] AC-03: `./project.sh check`, `pytest -q tests/test_gui_page_and_schema.py`, `./project/governance-check.sh`, and `wellman check` pass.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

<!-- ticket-radar:start -->
## Ticket Radar

Initial planned-scope estimate; advisory only, not execution or merge approval.

| Measure | Initial assessment |
| --- | --- |
| Impact score | 48/100 |
| Complexity | M |
| Estimated effort | 50 min |
| Planning budget | 30 min |
| Split recommended | yes |

Diagnostics: RADAR-ACCEPTANCE-MISSING, RADAR-BUDGET-EXCEEDED.
<!-- ticket-radar:end -->
