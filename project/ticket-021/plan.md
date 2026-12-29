# Plan: ticket-021

Close the 3 non-closed `outputSchema` definitions in `operations/dockuri.json` (`gui_load_standard`, `gui_page_profiles`, `gui_defects_for_page`) while preserving `authority: "catalog_only_no_execution_grant"`, `grants_execution_authority: false`, and all 4 operation IDs/URIs/`inputSchema` definitions.

Add recursive `_assert_closed_schema` validation and live return-shape parity checks in `operations/test_dockuri_manifest.py` with zero skips and zero edits to `scripts/gui_page.py`.
