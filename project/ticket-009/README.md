# Ticket 009: Add gui_page and schema parity unit tests (PLF-003)

- **ID**: ticket-009
- **Owner**: agent:antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-14

## Goal and scope

Add `tests/test_gui_page_and_schema.py` covering `scripts/gui_page.py`, `standard/gui.standard.v1.json`, `schemas/gui-page.schema.json`, `schemas/gui-dsl.schema.json`, `schemas/gui-page-compare.schema.json`, and example page parity (completing the remaining `application` test deliverable of `PLF-003`).

## Acceptance criteria

- [x] AC-01: Scope is approved by a human owner (direct continuation request on PLF-003, 2026-12-14).
- [x] AC-02: `tests/test_gui_page_and_schema.py` validates `infer_kind`, `build_page`, `defects_for_page`, `compare_pages`, standard profiles, and schema files.
- [x] AC-03: `pytest tests/test_gui_page_and_schema.py`, `./scripts/validate.sh`, and `./project/governance-check.sh --actor agent` pass.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
