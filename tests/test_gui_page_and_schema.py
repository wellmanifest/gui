"""Unit tests for wellmanifest/gui schemas, standard profile, and scripts/gui_page.py."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import gui_page


def test_standard_and_schemas_load_with_expected_ids() -> None:
    std = gui_page.load_standard()
    assert std["placement"]["adopt"] == "wellmanifest/gui"
    assert std["authority"] == "propose-only"

    profiles = gui_page.page_profiles(std)
    for kind in ("landing", "marketplace", "article", "form", "auth", "panel", "unknown"):
        assert kind in profiles
        assert "visualBudgets" in profiles[kind]

    dsl_schema = json.loads((REPO_ROOT / "schemas" / "gui-dsl.schema.json").read_text(encoding="utf-8"))
    page_schema = json.loads((REPO_ROOT / "schemas" / "gui-page.schema.json").read_text(encoding="utf-8"))
    compare_schema = json.loads((REPO_ROOT / "schemas" / "gui-page-compare.schema.json").read_text(encoding="utf-8"))

    assert dsl_schema["$id"] == "https://wellmanifest.com/schemas/gui-dsl/v1"
    assert page_schema["$id"] == "https://wellmanifest.com/schemas/gui-page/v1"
    assert compare_schema["$id"] == "https://wellmanifest.com/schemas/gui-page-compare/v1"


def test_infer_kind_covers_all_surface_roles() -> None:
    assert gui_page.infer_kind("https://x.test/", "Workspace", {"chrome": {"itemSectionToolbar": True}}) == "panel"
    assert gui_page.infer_kind("https://x.test/login", "Sign in", {"landmarks": {"form": True}}) == "auth"
    assert gui_page.infer_kind("https://x.test/kontakt", "Contact", {"landmarks": {"form": True}}) == "form"
    assert gui_page.infer_kind("https://x.test/privacy", "Privacy", {"landmarks": {"article": True}}) == "article"
    assert gui_page.infer_kind("https://x.test/catalog", "Catalog", {"landmarks": {"listing": True}}) == "marketplace"
    assert (
        gui_page.infer_kind(
            "https://x.test/",
            "Home",
            {"landmarks": {"headingOutline": [{"tag": "H1"}, {"tag": "H2"}, {"tag": "H2"}, {"tag": "H3"}]}},
        )
        == "landing"
    )
    assert gui_page.infer_kind("https://x.test/misc", "Misc", {}) == "unknown"


def test_build_page_and_defects_detect_budget_and_chrome_violations() -> None:
    page = gui_page.build_page(
        url="https://x.test/panel",
        title="Control Panel",
        intent_kind="panel",
        source="playwright-probe",
        structure={
            "chrome": {"itemSectionToolbar": False},
            "landmarks": {"footer": False, "h1": False, "main": False, "headingOutline": [{"tag": "H1"}]},
        },
        tokens={"fontFamilyCount": 9, "colorCount": 40, "fontSizeCount": 14},
    )
    assert page["schema"] == gui_page.PAGE_SCHEMA
    codes = {d["code"] for d in page["defects"]}
    assert "GUI-PAGE-KIND-001" in codes
    assert "GUI-VIS-FONT-001" in codes
    assert "GUI-VIS-COLOR-001" in codes
    assert "GUI-VIS-TYPE-001" in codes
    assert "GUI-VIS-STRUCT-002" in codes
    assert "GUI-VIS-STRUCT-003" in codes
    assert "GUI-VIS-STRUCT-004" in codes
    assert "GUI-PAGE-CHROME-001" in codes


def test_compare_pages_and_example_fixtures() -> None:
    obs_market = json.loads((REPO_ROOT / "examples" / "pages" / "observed-marketplace.page.json").read_text(encoding="utf-8"))
    decl_panel = json.loads((REPO_ROOT / "examples" / "pages" / "declared-panel-contact.page.json").read_text(encoding="utf-8"))

    same = gui_page.compare_pages(obs_market, obs_market)
    assert same["schema"] == gui_page.COMPARE_SCHEMA
    assert same["comparable"] == "same-kind"
    assert same["deltas"] == []

    cross = gui_page.compare_pages(obs_market, decl_panel)
    assert cross["comparable"] == "cross-kind"
    assert any(d["code"] == "GUI-PAGE-KIND-002" for d in cross["defects"])
    assert any(delta["kind"] == "page.kind" for delta in cross["deltas"])
