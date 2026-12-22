"""Check both marketplaces and optionally a release archive without editing skills."""
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile

import yaml

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/mag-stack"
SKILLS = PLUGIN / "skills"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_catalog(data, expected):
    entry, = data["plugins"]
    require(data["name"] == entry["name"] == "mag-stack", "Unexpected marketplace or plugin name")
    require(entry["source"] == expected, "Incorrect plugin source")


def validate(archive=None):
    path = "./plugins/mag-stack"
    check_catalog(read(ROOT / ".agents/plugins/marketplace.json"), {"source": "local", "path": path})
    check_catalog(read(ROOT / ".claude-plugin/marketplace.json"), path)
    manifest = read(PLUGIN / "plugin.json")
    require(manifest == read(PLUGIN / ".claude-plugin/plugin.json"), "Plugin manifests differ")
    require(manifest["name"] == "mag-stack" and manifest["description"].strip(), "Invalid metadata")
    require(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", manifest["version"]), "Expected X.Y.Z")

    for item in (PLUGIN, *PLUGIN.rglob("*")):
        require(not item.is_symlink(), f"Symlink in package: {item}")
    files = {p for p in PLUGIN.rglob("*") if p.is_file()}
    skills = sorted(SKILLS.iterdir())
    require(SKILLS / "magnus" in skills, "Missing magnus entry point")
    expected = {PLUGIN / "plugin.json", PLUGIN / ".claude-plugin/plugin.json"}
    for skill in skills:
        expected.update(validate_skill(skill, archive if skill.name == "magnus" else None))
    require(files == expected, "Unexpected or missing plugin files")
    print(f"Validated mag-stack {manifest['version']} with skills {', '.join(s.name for s in skills)}")


def validate_skill(skill, archive=None):
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill.name), f"Invalid name: {skill}")
    index = skill / "SKILL.md"
    refs = set((skill / "references").glob("*.md"))
    start, header, body = index.read_text(encoding="utf-8").split("---\n", 2)
    meta = yaml.safe_load(header)
    require(not start and meta["name"] == skill.name and meta["description"].strip() and body.strip(),
            "Invalid skill header or empty body")
    linked = set()
    for doc in refs | {index}:
        for target in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if target.startswith(("https://", "http://", "#", "mailto:")):
                continue
            dest = (doc.parent / target.split("#")[0]).resolve()
            require(dest in refs | {index}, f"Invalid link in {doc.name}: {target}")
            if doc == index:
                linked.add(dest)
    require(linked == refs and (refs or skill.name != "magnus"), "Router must link each reference")
    if archive:
        with ZipFile(archive) as bundle:
            expected = {str(p.relative_to(skill.parent)): p for p in refs | {index}}
            names = [n for n in bundle.namelist() if n not in ("magnus/", "magnus/references/")]
            require(sorted(names) == sorted(expected), "Unexpected archive contents")
            for name, source in expected.items():
                require(bundle.read(name) == source.read_bytes(), f"Archive mismatch: {name}")
    return refs | {index}


if __name__ == "__main__":
    validate(*sys.argv[1:])
