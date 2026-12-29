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


def _sample_fakturapp2_profile() -> dict:
    return {
        "schema": "wellmanifest.gui/registry-frontend/v1",
        "placement": {"home": "dockuri", "shape": "application", "adopt": ["wellmanifest/gui", "wellmanifest/registry"]},
        "authority": "propose-only",
        "grants_execution_authority": False,
        "adopts": ["wellmanifest/gui", "wellmanifest/registry", "wellmanifest/uriprocess", "wellmanifest/jsonl"],
        "registryRefs": [
            {
                "id": "fakturapp2-ui",
                "sourceKind": "ui-component",
                "projectionRef": "generated/ui-registry.json",
                "specSha256": "sha256:" + ("a" * 64),
            }
        ],
        "components": [
            {
                "id": "fakturapp2.invoice-form",
                "uri": "urn:wellmanifest:ui:fakturapp2:invoice-form@1",
                "definitionKind": "view",
                "renderMode": "html",
                "layoutEngine": "css-grid",
                "runtimeRef": "urn:wellmanifest:runtime:web-shell@1",
                "states": ["loading", "ready", "empty", "error"],
                "events": ["invoice.draft.save", "invoice.preview.open"],
                "cachePolicy": "org_scoped_read_only",
                "adapterProtocols": ["rest_openapi", "uri_process"],
                "operationKinds": ["read", "command"],
            }
        ],
        "cascade": {
            "layers": ["application", "component", "personalization-jsonl"],
            "personalizationFormat": "wellmanifest.jsonl/v1",
            "allowedOverrideScopes": ["data", "theme", "layout"],
            "forbidsAuthorityOverrides": True,
            "forbidsSecretLiterals": True,
        },
        "parityMatrix": {
            "locales": ["pl", "en", "de"],
            "themes": ["white", "dark"],
            "viewports": [
                {"name": "mobile", "width": 375, "height": 812},
                {"name": "pc", "width": 1440, "height": 900},
            ],
            "pixelTolerance": 0.02,
            "criterion": "All required view states render without horizontal overflow or unstyled contrast failure.",
        },
    }


def _sample_fabless_profile() -> dict:
    return {
        "schema": "wellmanifest.gui/registry-frontend/v1",
        "placement": {"home": "dockuri", "adopt": "wellmanifest/gui"},
        "authority": "propose-only",
        "grants_execution_authority": False,
        "adopts": ["wellmanifest/gui", "wellmanifest/registry", "wellmanifest/uriprocess"],
        "registryRefs": [
            {
                "id": "fabless-ui",
                "sourceKind": "ui-component",
                "projectionRef": "generated/fabless-ui-registry.json",
            }
        ],
        "components": [
            {
                "id": "fabless.process-flow-canvas",
                "uri": "urn:wellmanifest:ui:fabless:process-flow-canvas@1",
                "definitionKind": "component",
                "renderMode": "svg_document",
                "layoutEngine": "svg",
                "runtimeRef": "urn:wellmanifest:runtime:svg-host@1",
                "states": ["loading", "ready", "empty", "error"],
                "events": ["process.node.select"],
                "cachePolicy": "none",
                "adapterProtocols": ["uri_process"],
                "operationKinds": ["read"],
            }
        ],
        "cascade": {
            "layers": ["application", "component", "personalization-jsonl"],
            "personalizationFormat": "wellmanifest.jsonl/v1",
            "allowedOverrideScopes": ["data", "theme", "layout"],
            "forbidsAuthorityOverrides": True,
            "forbidsSecretLiterals": True,
        },
        "parityMatrix": {
            "locales": ["en"],
            "themes": ["white", "dark"],
            "viewports": [{"name": "desktop", "width": 1280, "height": 720}],
            "pixelTolerance": 0.01,
            "criterion": "SVG process nodes and labels remain legible and selectable across themes.",
        },
    }


def test_registry_frontend_schema_contract_and_cross_domain_fixtures() -> None:
    schema = json.loads((REPO_ROOT / "schemas" / "gui-registry-frontend.schema.json").read_text(encoding="utf-8"))
    assert schema["$id"] == "https://wellmanifest.com/schemas/gui-registry-frontend/v1"
    assert schema["additionalProperties"] is False
    assert schema["properties"]["schema"]["const"] == "wellmanifest.gui/registry-frontend/v1"
    assert schema["properties"]["authority"]["const"] == "propose-only"
    assert schema["properties"]["grants_execution_authority"]["const"] is False

    std = gui_page.load_standard()
    principle_ids = {p["id"] for p in std["principles"]}
    for pid in ("registry-driven-components", "declarative-jsonl-cascade", "explicit-visual-parity"):
        assert pid in principle_ids

    comp_props = schema["properties"]["components"]["items"]["properties"]
    assert comp_props["renderMode"]["enum"] == ["html", "svg_document", "svg_image"]
    assert comp_props["definitionKind"]["enum"] == ["component", "layout", "theme", "view"]
    assert comp_props["cachePolicy"]["enum"] == ["none", "org_scoped_read_only"]
    assert schema["properties"]["cascade"]["properties"]["allowedOverrideScopes"]["items"]["enum"] == [
        "data",
        "theme",
        "layout",
    ]

    try:
        from jsonschema import Draft202012Validator  # type: ignore
    except ImportError:
        Draft202012Validator = None

    if Draft202012Validator is not None:
        validator = Draft202012Validator(schema)
        validator.validate(_sample_fakturapp2_profile())
        validator.validate(_sample_fabless_profile())

        bad_auth = _sample_fakturapp2_profile()
        bad_auth["grants_execution_authority"] = True
        assert list(validator.iter_errors(bad_auth))

        bad_cascade = _sample_fakturapp2_profile()
        bad_cascade["cascade"]["allowedOverrideScopes"] = ["data", "auth"]
        assert list(validator.iter_errors(bad_cascade))

        bad_states = _sample_fakturapp2_profile()
        bad_states["components"][0]["states"] = ["loading", "ready", "empty"]
        assert list(validator.iter_errors(bad_states))

        bad_render = _sample_fabless_profile()
        bad_render["components"][0]["renderMode"] = "eval"
        assert list(validator.iter_errors(bad_render))
