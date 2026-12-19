#!/usr/bin/env python3
"""Negative and positive checks for exact AM2 cache reuse."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import am2_ci_cache as c


class CacheTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.books = self.root / c.BOOKDIR
        self.books.mkdir(parents=True)
        self.chapter = self.root / "chapters/pl/mathematical_analysis_ii/01.tex"
        self.chapter.parent.mkdir(parents=True)
        self.chapter.write_text("chapter")
        self.master = self.books / (c.JOB + ".tex")
        self.master.write_text("master")
        self.aux = self.root / c.EXTERNAL
        self.aux.write_text("external labels")
        self.other = self.root / "other-input.tex"
        self.other.write_text("other")
        self.cache = self.root / "cache"
        self.recorder = self.root / "am2.fls"
        self.recorder.write_text(
            f"PWD {self.books}\nINPUT {self.master}\nINPUT {self.chapter}\n"
            f"INPUT {self.aux}\nINPUT {self.other}\nINPUT {c.JOB}.aux\n"
        )
        self.fingerprint = "a" * 64
        for ext, content in (("pdf", b"%PDF-1.5\n"), ("aux", b"aux"), ("log", b"clean")):
            (self.books / (c.JOB + "." + ext)).write_bytes(content)
        with patch.dict(os.environ, {"GITHUB_SHA": "b" * 40, "GITHUB_RUN_ID": "123"}):
            c.pack(self.root, self.cache, self.recorder, self.fingerprint)
        for name in c.OUTPUTS:
            (self.books / name).unlink()

    def test_unrelated_cloud_packages_do_not_invalidate_toolchain(self):
        first = b"texlive-base\t1\ntexlive-latex-extra\t2\nazure-agent\t3\n"
        second = b"texlive-base\t1\ntexlive-latex-extra\t2\naws-agent\t4\n"
        self.assertEqual(c.tex_packages(first), c.tex_packages(second))

    def test_tex_package_update_invalidates_toolchain(self):
        first = b"texlive-base\t1\ntexlive-latex-extra\t2\n"
        second = b"texlive-base\t1\ntexlive-latex-extra\t3\n"
        self.assertNotEqual(c.tex_packages(first), c.tex_packages(second))

    def test_missing_tex_inventory_is_not_accepted(self):
        with self.assertRaises(ValueError):
            c.tex_packages(b"aws-agent\t4\n")

    def test_selected_native_format_is_hashed(self):
        fmt = self.root / "pdflatex.fmt"
        fmt.write_bytes(b"first format")
        with patch.object(c.subprocess, "check_output", return_value=str(fmt) + "\n") as query:
            first = c.format_identity(self.root)
            self.assertEqual(first, {str(fmt): c.digest(fmt)})
            self.assertEqual(query.call_args.kwargs["cwd"], self.books)
            fmt.write_bytes(b"changed format")
            self.assertNotEqual(first, c.format_identity(self.root))

    def test_missing_native_format_is_not_accepted(self):
        with patch.object(c.subprocess, "check_output", return_value="\n"):
            with self.assertRaises(ValueError):
                c.format_identity(self.root)

    def test_exact_restore(self):
        c.restore(self.root, self.cache, self.fingerprint)
        self.assertEqual(c.checked_outputs(self.books), c.checked_outputs(self.cache))

    def test_wrong_key(self):
        with self.assertRaises(ValueError):
            c.restore(self.root, self.cache, "c" * 64)

    def test_external_aux_changes(self):
        self.aux.write_text("changed labels")
        with self.assertRaises(ValueError):
            c.restore(self.root, self.cache, self.fingerprint)

    def test_actual_extra_input_changes(self):
        self.other.write_text("changed")
        with self.assertRaises(ValueError):
            c.restore(self.root, self.cache, self.fingerprint)

    def test_chapter_changes(self):
        self.chapter.write_text("changed")
        with self.assertRaises(ValueError):
            c.restore(self.root, self.cache, self.fingerprint)

    def test_missing_input(self):
        self.other.unlink()
        with self.assertRaises(ValueError):
            c.restore(self.root, self.cache, self.fingerprint)

    def test_tampered_output(self):
        (self.cache / (c.JOB + ".aux")).write_text("tampered")
        with self.assertRaises(ValueError):
            c.restore(self.root, self.cache, self.fingerprint)

    def test_bad_log(self):
        (self.cache / (c.JOB + ".log")).write_text("There were undefined references")
        with self.assertRaises(ValueError):
            c.restore(self.root, self.cache, self.fingerprint)

    def test_incomplete_recorder(self):
        self.recorder.write_text(f"INPUT {self.master}\n")
        with self.assertRaises(ValueError):
            c.capture_inputs(self.root, self.recorder)

    def test_incomplete_cache(self):
        (self.cache / (c.JOB + ".pdf")).unlink()
        with self.assertRaises(ValueError):
            c.restore(self.root, self.cache, self.fingerprint)


if __name__ == "__main__":
    unittest.main()
