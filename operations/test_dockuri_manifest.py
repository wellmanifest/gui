# SPDX-License-Identifier: Apache-2.0
"""Conformance and live read-only invocation tests for operations/dockuri.json."""

from __future__ import annotations

import importlib.util
import inspect
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "operations" / "dockuri.json"
SECRET_PATTERN = re.compile(
    r"(?:"
    + "gh"
    + r"p_|"
    + "github_"
    + r"pat_|"
    + "sk"
    + r"-[A-Za-z0-9_-]{12,}|"
    + "AK"
    + r"IA[0-9A-Z]{16}|"
    + "PRIV"
    + r"ATE KEY|"
    + r"bearer\s+[A-Za-z0-9._-]{16,})",
    re.IGNORECASE,
)


def _load_strict(path: Path) -> dict:
    def unique_object(pairs: list[tuple[str, object]]) -> dict:
        result: dict = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key: {key}")
            result[key] = value
        return result

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def _load_module_from_path(rel_path: str):
    file_path = ROOT / rel_path
    mod_name = "gui_dockuri_" + rel_path.replace("/", "_").removesuffix(".py")
    spec = importlib.util.spec_from_file_location(mod_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load module from {file_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = module
    spec.loader.exec_module(module)
    return module


class GuiDockuriManifestTests(unittest.TestCase):
    def test_manifest_is_closed_read_only_and_secret_free(self) -> None:
        raw_text = MANIFEST_PATH.read_text(encoding="utf-8")
        self.assertIsNone(SECRET_PATTERN.search(raw_text))
        self.assertNotIn("/" + "home/", raw_text)

        manifest = _load_strict(MANIFEST_PATH)
        self.assertEqual(manifest["schema"], "wellmanifest.dockuri/manifest/v1")
        self.assertEqual(manifest["app"], "wellmanifest-gui")
        self.assertEqual(manifest["repository"], "https://github.com/wellmanifest/gui")
        self.assertEqual(manifest["authority"], "catalog_only_no_execution_grant")
        self.assertIs(manifest["grants_execution_authority"], False)

        ops = manifest["operations"]
        self.assertEqual(len(ops), 4)
        self.assertEqual(len({op["id"] for op in ops}), 4)
        self.assertEqual(len({op["uri"] for op in ops}), 4)

        for op in ops:
            self.assertTrue(op["uri"].startswith("proc://wellmanifest-gui/"))
            self.assertTrue(op["uri"].endswith("/v1"))
            self.assertTrue(op["effects"])
            self.assertTrue(set(op["effects"]).issubset({"pure", "read"}))
            self.assertEqual(op["inputSchema"]["type"], "object")
            self.assertIs(op["inputSchema"]["additionalProperties"], False)

    def test_all_four_runtime_refs_resolve_match_signatures_and_invoke(self) -> None:
        original_path = list(sys.path)
        scripts_dir = str(ROOT / "scripts")
        try:
            if scripts_dir not in sys.path:
                sys.path.insert(0, scripts_dir)

            manifest = _load_strict(MANIFEST_PATH)
            loaded_modules: dict[str, object] = {}
            resolved: dict[str, object] = {}
            for op in manifest["operations"]:
                rel_path, symbol = op["runtimeRef"].split(":", 1)
                self.assertTrue(rel_path.startswith("scripts/"), rel_path)
                module = loaded_modules.get(rel_path)
                if module is None:
                    module = _load_module_from_path(rel_path)
                    loaded_modules[rel_path] = module
                target = getattr(module, symbol, None)
                self.assertTrue(callable(target), f"{op['runtimeRef']} is not callable")
                params = set(inspect.signature(target).parameters)
                self.assertTrue(set(op["inputSchema"]["required"]).issubset(params))
                self.assertTrue(set(op["inputSchema"]["properties"]).issubset(params))
                resolved[op["id"]] = target

            std = resolved["gui_load_standard"]()
            self.assertIsInstance(std, dict)
            self.assertIn("page_profiles", std)

            profiles = resolved["gui_page_profiles"](std)
            self.assertIsInstance(profiles, dict)
            self.assertIn("article", profiles)

            kind = resolved["gui_infer_kind"](
                "https://example.com/docs/guide",
                "Guide",
                {"landmarks": {"article": True}},
            )
            self.assertEqual(kind, "article")

            sample_page = {
                "page": {"kind": "article", "id": "home"},
                "structure": {"landmarks": {"main": True, "h1": "Hello"}, "chrome": {}},
                "visual": {"budgets": {"fontFamilies": 1, "colors": 4, "fontSizes": 3}},
            }
            defects = resolved["gui_defects_for_page"](sample_page)
            self.assertIsInstance(defects, list)
            self.assertGreater(len(defects), 0)
        finally:
            sys.path[:] = original_path


if __name__ == "__main__":
    unittest.main()
