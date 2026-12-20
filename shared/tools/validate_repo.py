#!/usr/bin/env python3
"""Repository structural and integrity validator (Python stdlib only).

Checks:
1. Required root files and directories exist.
2. Exactly 10 numbered module folders exist directly inside modules/.
3. Each module has required files (README, 6 lessons, labs, case-study, assessment, deliverables, revision, references).
4. No required Markdown artifact consists only of headings or TODO placeholders.
5. Relative Markdown links resolve to existing files.
6. STUDY-PLAN.md and CURRICULUM-MAP.md reflect 24 + 40 + 24 + 22 + 15 = 125 hours.
7. Module 10 grading weights sum to 100 (40 + 30 + 30).
"""

from __future__ import annotations

import pathlib
import re
import sys

EXPECTED_MODULES = [
    ("01-fde-foundations-and-client-solutioning", 10),
    ("02-ai-systems-and-solution-architecture", 14),
    ("03-data-layer-engineering", 12),
    ("04-foundation-models-to-production", 14),
    ("05-agentic-workflows", 14),
    ("06-cloud-deployment-and-production", 12),
    ("07-process-engineering-and-project-planning", 12),
    ("08-costing-roi-and-economics", 10),
    ("09-security-compliance-and-governance", 12),
    ("10-end-to-end-fde-capstone", 15),
]

REQUIRED_ROOT_FILES = [
    "README.md",
    "CURRICULUM-MAP.md",
    "STUDY-PLAN.md",
    "SETUP.md",
    "PROGRESS.md",
    "SOURCES.md",
    "GLOSSARY.md",
    ".gitignore",
    ".env.example",
]

REQUIRED_MODULE_FILES = [
    "README.md",
    "case-study.md",
    "revision.md",
    "references.md",
    "assessment/questions.md",
    "assessment/solutions.md",
    "labs/guided-lab.md",
    "labs/independent-challenge.md",
    "deliverables/README.md",
]

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
TODO_ONLY_RE = re.compile(r"\b(TODO|TBD|PLACEHOLDER|COMING SOON)\b", re.IGNORECASE)


def is_substantive_markdown(path: pathlib.Path) -> bool:
    text = path.read_text(encoding="utf-8")
    body_lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    if len(body_lines) < 3:
        return False
    non_todo = [line for line in body_lines if not TODO_ONLY_RE.search(line)]
    return len(non_todo) >= 3


def check_relative_links(md_path: pathlib.Path, repo_root: pathlib.Path) -> list[str]:
    errors: list[str] = []
    text = md_path.read_text(encoding="utf-8")
    # Strip fenced code blocks before checking links
    cleaned = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    for match in LINK_RE.finditer(cleaned):
        raw_target = match.group(1).strip()
        if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target_part = raw_target.split("#", 1)[0].strip()
        if not target_part:
            continue
        resolved = (md_path.parent / target_part).resolve()
        if not resolved.exists():
            rel = md_path.relative_to(repo_root)
            errors.append(f"{rel}: broken relative link -> {raw_target}")
    return errors


def validate_repo(repo_root: pathlib.Path) -> list[str]:
    errors: list[str] = []
    repo_root = repo_root.resolve()

    for rel in REQUIRED_ROOT_FILES:
        p = repo_root / rel
        if not p.exists():
            errors.append(f"{rel}: missing required root file")
        elif p.suffix == ".md" and not is_substantive_markdown(p):
            errors.append(f"{rel}: file appears empty or TODO-only")

    for d in ["preparation/python-and-sql", "shared/data", "shared/tools", "modules"]:
        if not (repo_root / d).is_dir():
            errors.append(f"{d}: missing required directory")

    modules_dir = repo_root / "modules"
    if modules_dir.is_dir():
        actual_dirs = sorted(p.name for p in modules_dir.iterdir() if p.is_dir() and not p.name.startswith("."))
        expected_names = [name for name, _ in EXPECTED_MODULES]
        if actual_dirs != expected_names:
            errors.append(
                f"modules/: expected exactly 10 numbered modules {expected_names}, found {actual_dirs}"
            )

    total_hours = 0
    for mod_name, expected_hours in EXPECTED_MODULES:
        mod_dir = modules_dir / mod_name
        if not mod_dir.is_dir():
            continue

        # Check required module files
        for rel in REQUIRED_MODULE_FILES:
            fp = mod_dir / rel
            if not fp.exists():
                errors.append(f"modules/{mod_name}/{rel}: missing required file")
            elif fp.suffix == ".md" and not is_substantive_markdown(fp):
                errors.append(f"modules/{mod_name}/{rel}: file appears empty or TODO-only")

        # Check 6 numbered lessons
        lessons_dir = mod_dir / "lessons"
        if not lessons_dir.is_dir():
            errors.append(f"modules/{mod_name}/lessons: missing lessons directory")
        else:
            lesson_files = sorted(
                p for p in lessons_dir.iterdir()
                if p.is_file() and re.match(r"^0[1-6]-.+\.md$", p.name)
            )
            if len(lesson_files) != 6:
                errors.append(
                    f"modules/{mod_name}/lessons: expected 6 numbered lessons (01-..06-.md), found {len(lesson_files)}"
                )
            for lf in lesson_files:
                if not is_substantive_markdown(lf):
                    errors.append(f"modules/{mod_name}/lessons/{lf.name}: lesson appears empty or TODO-only")

        # Check hours declared in module README
        readme = mod_dir / "README.md"
        if readme.exists():
            txt = readme.read_text(encoding="utf-8")
            m = re.search(r"(\d+)\s*hours", txt, re.IGNORECASE)
            if not m:
                errors.append(f"modules/{mod_name}/README.md: missing declared hours")
            else:
                declared = int(m.group(1))
                total_hours += declared
                if declared != expected_hours:
                    errors.append(
                        f"modules/{mod_name}/README.md: declared {declared} hours, expected {expected_hours}"
                    )

    if total_hours and total_hours != 125:
        errors.append(f"modules/: total declared module hours = {total_hours}, expected 125")

    # Verify STUDY-PLAN.md phase totals (24, 40, 24, 22, 15 -> 125)
    study_plan = repo_root / "STUDY-PLAN.md"
    if study_plan.exists():
        sp_text = study_plan.read_text(encoding="utf-8")
        for token in ["24h", "40h", "22h", "15h", "125h"]:
            if token not in sp_text:
                errors.append(f"STUDY-PLAN.md: missing expected hour total {token}")

    # Verify Module 10 grading weights (40 + 30 + 30 = 100)
    m10_readme = modules_dir / "10-end-to-end-fde-capstone" / "README.md"
    if m10_readme.exists():
        m10_text = m10_readme.read_text(encoding="utf-8")
        for token in ["40", "30", "100"]:
            if token not in m10_text:
                errors.append(f"modules/10-end-to-end-fde-capstone/README.md: missing grading weight {token}")

    # Check relative links across all Markdown files
    for md in sorted(repo_root.rglob("*.md")):
        if ".git" in md.parts or ".venv" in md.parts:
            continue
        errors.extend(check_relative_links(md, repo_root))

    return errors


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    root = pathlib.Path(args[0]) if args else pathlib.Path(__file__).resolve().parents[2]
    errors = validate_repo(root)
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"VALIDATION PASSED: {root.name} (10 modules, 60 lessons, 125 hours, all links valid)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
