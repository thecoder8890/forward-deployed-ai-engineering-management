"""Unit tests for shared/tools/validate_repo.py using isolated temporary fixtures."""

from __future__ import annotations

import pathlib
import tempfile
import unittest

from shared.tools.validate_repo import EXPECTED_MODULES, REQUIRED_MODULE_FILES, REQUIRED_ROOT_FILES, validate_repo


def build_valid_temp_repo(root: pathlib.Path) -> None:
    for rel in REQUIRED_ROOT_FILES:
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if rel == "STUDY-PLAN.md":
            p.write_text("# Study Plan\n\nPhase totals: 24h, 40h, 24h, 22h, 15h = 125h.\nLine two.\nLine three.\n", encoding="utf-8")
        else:
            p.write_text(f"# {rel}\n\nLine one.\nLine two.\nLine three.\n", encoding="utf-8")

    for d in ["preparation/python-and-sql", "shared/data", "shared/tools", "modules"]:
        (root / d).mkdir(parents=True, exist_ok=True)

    for mod_name, hours in EXPECTED_MODULES:
        mod_dir = root / "modules" / mod_name
        mod_dir.mkdir(parents=True, exist_ok=True)
        for rel in REQUIRED_MODULE_FILES:
            fp = mod_dir / rel
            fp.parent.mkdir(parents=True, exist_ok=True)
            if rel == "README.md":
                extra = "Weights: 40 + 30 + 30 = 100.\n" if mod_name.startswith("10-") else ""
                fp.write_text(f"# {mod_name}\n\nDuration: {hours} hours.\n{extra}Line two.\nLine three.\n", encoding="utf-8")
            else:
                fp.write_text(f"# {rel}\n\nSubstantive line 1.\nSubstantive line 2.\nSubstantive line 3.\n", encoding="utf-8")
        lessons_dir = mod_dir / "lessons"
        lessons_dir.mkdir(exist_ok=True)
        for idx in range(1, 7):
            (lessons_dir / f"0{idx}-topic.md").write_text(
                f"# Lesson 0{idx}\n\nLine 1.\nLine 2.\nLine 3.\n", encoding="utf-8"
            )


class ValidateRepoTests(unittest.TestCase):
    def test_valid_fixture_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            build_valid_temp_repo(root)
            self.assertEqual(validate_repo(root), [])

    def test_catches_missing_lesson(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            build_valid_temp_repo(root)
            (root / "modules/01-fde-foundations-and-client-solutioning/lessons/06-topic.md").unlink()
            errors = validate_repo(root)
            self.assertTrue(any("expected 6 numbered lessons" in e for e in errors), errors)

    def test_catches_broken_relative_link(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            build_valid_temp_repo(root)
            readme = root / "README.md"
            readme.write_text(
                readme.read_text(encoding="utf-8") + "\nSee [Missing](./does-not-exist.md).\n",
                encoding="utf-8",
            )
            errors = validate_repo(root)
            self.assertTrue(any("broken relative link" in e for e in errors), errors)

    def test_catches_incorrect_hours(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            build_valid_temp_repo(root)
            m01_readme = root / "modules/01-fde-foundations-and-client-solutioning/README.md"
            m01_readme.write_text("# M01\n\nDuration: 99 hours.\nLine two.\nLine three.\n", encoding="utf-8")
            errors = validate_repo(root)
            self.assertTrue(any("declared 99 hours, expected 10" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
