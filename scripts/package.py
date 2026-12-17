#!/usr/bin/env python3
"""Validate the draft's expected structure and build explicit-file ZIP archives."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = Path("plugins/lg-slide-kit")
SKILL = PLUGIN / "skills/lg-business-slides"
SKILL_FILES = [
    "SKILL.md",
    "LICENSE",
    "references/visual-style.md",
    "references/domain-adaptation.md",
    "references/ecrm-reporting.md",
    "references/layout-index.md",
    "assets/layout-examples.pptx",
    "assets/layout-preview.webp",
    "references/patterns.md",
    "references/writing-and-analysis.md",
    "references/quality-check.md",
    "references/style-tokens.json",
    "scripts/inspect_pptx.py",
]
PLUGIN_FILES = [PLUGIN / ".claude-plugin/plugin.json", PLUGIN / "README.md", PLUGIN / "LICENSE"] + [
    SKILL / name for name in SKILL_FILES
]
SOURCE_FILES = [Path(name) for name in [
    "README.md", "LICENSE", "THIRD_PARTY_NOTICES.md", "VALIDATION.md", "SHARING.md", ".gitignore", ".claude-plugin/marketplace.json",
    "scripts/package.py", "evals/acceptance-cases.json",
]] + PLUGIN_FILES


def read_expected(relative):
    path = ROOT / relative
    if not path.resolve().is_relative_to(ROOT):
        raise ValueError("File escapes repository: " + str(relative))
    if path.is_symlink() or any(parent.is_symlink() for parent in path.parents if parent != ROOT):
        raise ValueError("Symlinks are not packaged: " + str(relative))
    return path.read_bytes()


def validate():
    for relative in SOURCE_FILES:
        read_expected(relative)
    marketplace = json.loads(read_expected(Path(".claude-plugin/marketplace.json")))
    manifest = json.loads(read_expected(PLUGIN / ".claude-plugin/plugin.json"))
    json.loads(read_expected(SKILL / "references/style-tokens.json"))
    cases = json.loads(read_expected(Path("evals/acceptance-cases.json")))
    if marketplace.get("name") != "lg-slide-tools" or not marketplace.get("owner", {}).get("name"):
        raise ValueError("Marketplace name or owner is missing")
    if marketplace.get("plugins") != [{
        "name": "lg-slide-kit", "source": "./plugins/lg-slide-kit",
        "description": "Create and review LG-style business reporting slides",
    }]:
        raise ValueError("Marketplace entry does not match this package layout")
    if manifest.get("name") != "lg-slide-kit":
        raise ValueError("Unexpected plugin name")
    version = manifest.get("version", "")
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Expected a three-part version")
    text = read_expected(SKILL / "SKILL.md").decode("utf-8")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise ValueError("Missing SKILL.md frontmatter")
    # This package uses plain one-line YAML scalars, not a general YAML parser.
    frontmatter = text.split("---\n", 2)[1]
    metadata = {}
    for line in frontmatter.splitlines():
        key, value = line.split(":", 1)
        metadata[key] = value.strip()
    if set(metadata) != {"name", "description"}:
        raise ValueError("Unexpected skill metadata fields")
    if metadata["name"] != SKILL.name:
        raise ValueError("Skill name must match directory")
    if not 1 <= len(metadata["description"]) <= 1024:
        raise ValueError("Invalid description length")
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if not target.startswith(("https://", "http://", "#")):
            if not (ROOT / SKILL / target.split("#", 1)[0]).is_file():
                raise ValueError("Missing skill reference: " + target)
    case_ids = [case["id"] for case in cases.get("cases", [])]
    if len(case_ids) != 16 or len(set(case_ids)) != len(case_ids):
        raise ValueError("Expected sixteen uniquely named cross-topic acceptance cases")
    return version


def archive(destination, files, relative_to, archive_root):
    with ZipFile(destination, "w", compression=ZIP_DEFLATED, compresslevel=9) as package:
        for relative in sorted(files, key=str):
            name = (Path(archive_root) / relative.relative_to(relative_to)).as_posix()
            info = ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            package.writestr(info, read_expected(relative), compress_type=ZIP_DEFLATED, compresslevel=9)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check only; don't create archives")
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    version = validate()
    if args.check:
        print("Expected package structure passed. Native Claude validation is separate.")
        return
    args.output.mkdir(parents=True, exist_ok=True)
    plans = [
        ("lg-business-slides-v" + version + ".zip", [SKILL / name for name in SKILL_FILES], SKILL, SKILL.name),
        ("lg-slide-kit-v" + version + ".zip", PLUGIN_FILES, PLUGIN, PLUGIN.name),
        ("lg-slide-tools-v" + version + "-source.zip", SOURCE_FILES, Path("."), "lg-slide-tools"),
    ]
    checksums = []
    for name, files, relative_to, archive_root in plans:
        target = args.output / name
        archive(target, files, relative_to, archive_root)
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        checksums.append(digest + "  " + name)
        print(name + " (" + str(target.stat().st_size) + " bytes)")
    (args.output / "CHECKSUMS.txt").write_text("\n".join(checksums) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
