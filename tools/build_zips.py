#!/usr/bin/env python3
"""Build one ZIP per skill in dist/ for claude.ai and the Gemini app.

Usage: python3 tools/build_zips.py

claude.ai rejects settings that only Claude Code understands, so this keeps
only the frontmatter fields that every app accepts.
"""
import pathlib
import re
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


def clean(text):
    head, body = text.split("\n---\n", 1)
    keep = [line for line in head.splitlines()
            if not (m := re.match(r"([\w-]+):", line)) or m[1] in ALLOWED]
    return "\n".join(keep) + "\n---\n" + body


def main():
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    for skill in sorted((ROOT / "skills").iterdir()):
        if not (skill / "SKILL.md").is_file():
            continue
        with zipfile.ZipFile(dist / f"{skill.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for path in sorted(skill.rglob("*")):
                if path.is_dir() or path.name.startswith(".") or "__pycache__" in path.parts:
                    continue
                data = path.read_bytes()
                if path.name == "SKILL.md":
                    data = clean(data.decode("utf-8")).encode("utf-8")
                z.writestr(path.relative_to(skill.parent).as_posix(), data)
        print(f"dist/{skill.name}.zip")


if __name__ == "__main__":
    main()
