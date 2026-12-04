"""Selected pilot packs must preserve real sources and fail closed on drift."""
from contextlib import closing
import copy
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from backend.latex_parser import build_database
from scripts import prepare_local_lean_pilot as pilot
from scripts import prepare_selected_lean_pilot as selected


class SelectedLeanPilotTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.selection = selected.load_selection(selected.DEFAULT_SELECTION.read_bytes())
        folder = Path("chapters/pl/logic_and_set_theory")
        for module in ("01", "02"):
            source = next((pilot.ROOT / folder).glob(module + "-*.tex"))
            target = self.root / folder / source.name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(source.read_bytes())
        self.database = self.root / "index.db"
        build_database(self.root / "chapters/pl", self.database, recursive=True)
        self.con = sqlite3.connect(self.database)
        self.con.row_factory = sqlite3.Row
        self.addCleanup(self.con.close)

    def build(self, selection=None):
        return selected.build_requests(self.con, self.root, self.selection if selection is None else selection)

    def test_real_cases_preserve_complete_sources_and_explicit_context(self):
        before = {p: p.read_bytes() for p in (self.root / "chapters/pl").rglob("*.tex")}
        with patch("socket.socket") as network, patch("subprocess.Popen") as process:
            pack = self.build()
        network.assert_not_called()
        process.assert_not_called()
        self.assertEqual(len(pack["requests"]), 4)
        for case, request in zip(self.selection["cases"], pack["requests"]):
            item, _ = pilot.prepare_case(self.con, self.root, case["module"], case["label"])
            payload = json.loads(request["input"])
            self.assertEqual(payload["source"]["source_latex"], item["source_latex"])
            self.assertEqual(payload["source"]["source_sha256"], item["source_sha256"])
            self.assertEqual([(x["start_line"], x["end_line"]) for x in payload["context"]],
                             [tuple(x) for x in case["context_ranges"]])
            self.assertLessEqual(request["input_bytes"], 32768)
            self.assertEqual(hashlib.sha256(request["input"].encode()).hexdigest(), request["input_sha256"])
            self.assertEqual(request["semantic_review"], "required")
        for key in ("model_called", "execution_allowed", "external_transfer_allowed", "certificate"):
            self.assertIs(pack[key], False)
        self.assertEqual(pack["independent_review"], "pending")
        self.assertEqual(before, {p: p.read_bytes() for p in before})
        self.assertEqual(pack, self.build())

    def test_missing_duplicate_reordered_and_extra_cases_are_rejected(self):
        for cases in (self.selection["cases"][:-1], self.selection["cases"] + self.selection["cases"][:1],
                      self.selection["cases"][::-1], [self.selection["cases"][0]] * 4):
            with self.subTest(cases=cases), self.assertRaises(ValueError):
                self.build({"schema_version": 1, "cases": cases})

    def test_unknown_authority_fields_and_invalid_pins_are_rejected(self):
        for change in ("authority", "schema_bool", "digest", "empty_context", "case_field"):
            value = copy.deepcopy(self.selection)
            if change == "authority":
                value["execution_allowed"] = True
            elif change == "schema_bool":
                value["schema_version"] = True
            elif change == "digest":
                value["cases"][0]["expected_file_sha256"] = "0" * 63
            elif change == "empty_context":
                value["cases"][0]["context_ranges"] = []
            else:
                value["cases"][0]["certificate"] = True
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.build(value)

    def test_stale_selection_is_not_repaired_automatically(self):
        for case_index in range(4):
            value = copy.deepcopy(self.selection)
            value["cases"][case_index]["expected_document_sha256"] = "0" * 64
            with self.subTest(case=case_index), self.assertRaisesRegex(ValueError, "changed"):
                self.build(value)

    def test_source_change_after_its_request_invalidates_entire_batch(self):
        original = selected.prepare_request

        def mutate_after_last(*args, **kwargs):
            result = original(*args, **kwargs)
            if kwargs["label"] == "thm:swap-mixed":
                path = next((self.root / "chapters/pl/logic_and_set_theory").glob("01-*.tex"))
                path.write_bytes(path.read_bytes() + b"% changed after first request\n")
            return result

        with patch.object(selected, "prepare_request", side_effect=mutate_after_last):
            with self.assertRaisesRegex(ValueError, "index differs"):
                self.build()

    def test_loader_rejects_duplicate_keys_nonfinite_and_oversized_input(self):
        raw = json.dumps(self.selection).encode()
        invalid = [b'{"schema_version":1,"schema_version":1,"cases":[]}',
                   raw.replace(b'"module": "LST-01"', b'"module":"LST-01","module":"LST-01"'),
                   b'{"schema_version":NaN,"cases":[]}', b'\xff', b'',
                   b' ' * (selected.MAX_SELECTION_BYTES + 1)]
        for value in invalid:
            with self.subTest(value=value[:80]), self.assertRaises(ValueError):
                selected.load_selection(value)

    def test_cli_writes_new_report_only_after_all_checks(self):
        selection_path = self.root / "selection.json"
        selection_path.write_text(json.dumps(self.selection), encoding="utf-8")
        output = self.root / "requests.json"
        args = ["--db", str(self.database), "--selection", str(selection_path), "--out", str(output)]
        with patch.object(pilot, "ROOT", self.root), patch("builtins.print"):
            selected.main(args)
            saved = output.read_bytes()
            self.assertEqual(json.loads(saved)["selection_file_sha256"],
                             hashlib.sha256(selection_path.read_bytes()).hexdigest())
            with self.assertRaises(FileExistsError):
                selected.main(args)
            self.assertEqual(saved, output.read_bytes())
            value = copy.deepcopy(self.selection)
            value["cases"][-1]["expected_file_sha256"] = "0" * 64
            selection_path.write_text(json.dumps(value), encoding="utf-8")
            missing = self.root / "must-not-exist.json"
            with self.assertRaises(ValueError):
                selected.main(args[:-1] + [str(missing)])
            self.assertFalse(missing.exists())
