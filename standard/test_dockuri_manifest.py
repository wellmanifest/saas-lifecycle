# SPDX-License-Identifier: Apache-2.0
"""Conformance and live read-only invocation tests for standard/dockuri.json."""

from __future__ import annotations

import importlib
import inspect
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STD_DIR = ROOT / "standard"
MANIFEST_PATH = STD_DIR / "dockuri.json"
SECRET_PATTERN = re.compile(
    r"(?:"
    + "gh" + r"p_|"
    + "github_" + r"pat_|"
    + "sk" + r"-[A-Za-z0-9_-]{12,}|"
    + "AK" + r"IA[0-9A-Z]{16}|"
    + "PRIV" + r"ATE KEY|"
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


class SaasLifecycleDockuriManifestTests(unittest.TestCase):
    def _assert_closed_schema(self, schema: object, path: str) -> None:
        self.assertIsInstance(schema, dict, f"{path}: schema must be an object")
        assert isinstance(schema, dict)
        stype = schema.get("type")
        if stype == "object":
            additional = schema.get("additionalProperties")
            self.assertIsNot(additional, True, f"{path}: additionalProperties=true is open")
            props = schema.get("properties")
            if isinstance(props, dict) and props:
                for key, sub in props.items():
                    self._assert_closed_schema(sub, f"{path}.properties.{key}")
            else:
                self.assertTrue(
                    additional is False or (isinstance(additional, dict) and bool(additional)),
                    f"{path}: object schema needs closed properties or typed additionalProperties",
                )
        elif stype == "array":
            items = schema.get("items")
            self.assertIsInstance(items, dict, f"{path}: array schema requires items object")
            self._assert_closed_schema(items, f"{path}.items")
        else:
            self.assertIsNotNone(stype, f"{path}: schema must declare type")

    def test_manifest_is_closed_read_only_and_secret_free(self) -> None:
        raw_text = MANIFEST_PATH.read_text(encoding="utf-8")
        self.assertIsNone(SECRET_PATTERN.search(raw_text))

        manifest = _load_strict(MANIFEST_PATH)
        self.assertEqual(manifest["schema"], "wellmanifest.dockuri/manifest/v1")
        self.assertEqual(manifest["app"], "wellmanifest-saas-lifecycle")
        self.assertEqual(manifest["repository"], "https://github.com/wellmanifest/saas-lifecycle")
        self.assertEqual(manifest["authority"], "catalog_only_no_execution_grant")
        self.assertIs(manifest["grants_execution_authority"], False)

        ops = manifest["operations"]
        self.assertEqual(len(ops), 6)
        op_ids = {op["id"] for op in ops}
        self.assertEqual(len(op_ids), 6)
        self.assertEqual(len({op["uri"] for op in ops}), 6)
        self.assertTrue(
            {"saas_lifecycle_run_all", "saas_lifecycle_validate_request", "saas_lifecycle_validate_receipt"}.issubset(op_ids)
        )
        self.assertTrue(
            {"run_all", "validate_request", "validate_receipt"}.isdisjoint(op_ids)
        )

        for op in ops:
            self.assertTrue(op["uri"].startswith("proc://wellmanifest-saas-lifecycle/"))
            self.assertTrue(op["uri"].endswith("/v1"))
            self.assertTrue(op["effects"])
            self.assertTrue(set(op["effects"]).issubset({"pure", "read"}))
            self.assertEqual(op["inputSchema"]["type"], "object")
            self.assertIs(op["inputSchema"]["additionalProperties"], False)
            self._assert_closed_schema(op["outputSchema"], f"{op['id']}.outputSchema")

    def test_all_six_runtime_refs_resolve_match_signatures_and_invoke(self) -> None:
        if str(STD_DIR) not in sys.path:
            sys.path.insert(0, str(STD_DIR))
        manifest = _load_strict(MANIFEST_PATH)
        ops_by_id = {op["id"]: op for op in manifest["operations"]}
        resolved: dict[str, object] = {}
        for op in manifest["operations"]:
            rel_path, symbol = op["runtimeRef"].split(":", 1)
            self.assertTrue(rel_path.startswith("standard/"), rel_path)
            mod_name = rel_path.removeprefix("standard/").removesuffix(".py")
            module = importlib.import_module(mod_name)
            target = getattr(module, symbol, None)
            self.assertTrue(callable(target), f"{op['runtimeRef']} is not callable")
            params = set(inspect.signature(target).parameters)
            self.assertTrue(set(op["inputSchema"]["required"]).issubset(params))
            self.assertTrue(set(op["inputSchema"]["properties"]).issubset(params))
            resolved[op["id"]] = target

        import saas_contracts
        import saas_examples

        contracts = saas_contracts.Contracts()
        run_all_res = resolved["saas_lifecycle_run_all"]()
        run_all_schema = ops_by_id["saas_lifecycle_run_all"]["outputSchema"]
        self.assertTrue(run_all_res["ok"])
        self.assertEqual(set(run_all_res), set(run_all_schema["required"]))
        self.assertEqual(run_all_res["schema"], run_all_schema["properties"]["schema"]["const"])
        self.assertTrue(all(isinstance(item, str) for item in run_all_res["adversarialRejected"]))

        self.assertIsNone(resolved["validate_offer"](contracts, saas_examples.offer_example()))
        self.assertIsNone(resolved["saas_lifecycle_validate_request"](contracts, saas_examples.request_example()))
        self.assertIsNone(resolved["validate_lifecycle"](contracts, saas_examples.lifecycle_example()))
        self.assertIsNone(resolved["saas_lifecycle_validate_receipt"](contracts, saas_examples.receipt_example()))

        ledger = resolved["project_usage_ledger"](contracts, saas_examples.usage_ledger_example(), 1000)
        ledger_req = set(ops_by_id["project_usage_ledger"]["outputSchema"]["required"])
        self.assertEqual(set(ledger), ledger_req)
        self.assertEqual(ledger["availableUnits"], 999)
        self.assertEqual(ledger["consumedUnits"], 1)
        self.assertEqual(ledger["entryCount"], 5)


if __name__ == "__main__":
    unittest.main()
