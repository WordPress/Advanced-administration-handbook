#!/usr/bin/env python3
"""Validate that every entry in bin/handbook-manifest.json points to an existing file."""

import json
import os
import sys
from pathlib import Path

SOURCE_PREFIX = "https://github.com/WordPress/Advanced-administration-handbook/blob/main/"
EXCLUDED_FILES = {"README.md"}


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    manifest_path = repo_root / "bin" / "handbook-manifest.json"

    if not manifest_path.is_file():
        print(f"::error::Manifest not found: {manifest_path}")
        return 1

    with manifest_path.open(encoding="utf-8") as handle:
        manifest = json.load(handle)

    missing_files = []
    unexpected_prefixes = []
    referenced_paths = set()

    for key, entry in manifest.items():
        source_url = entry.get("markdown_source", "")
        if not source_url.startswith(SOURCE_PREFIX):
            unexpected_prefixes.append((key, source_url))
            continue

        rel_path = source_url[len(SOURCE_PREFIX) :]
        referenced_paths.add(rel_path)

        if not (repo_root / rel_path).is_file():
            missing_files.append((key, rel_path))

    # Warn about repository markdown files not yet listed in the manifest.
    unlisted_files = []
    for md_file in sorted(repo_root.rglob("*.md")):
        rel = md_file.relative_to(repo_root).as_posix()
        if rel.startswith(".") or rel in EXCLUDED_FILES:
            continue
        if rel not in referenced_paths:
            unlisted_files.append(rel)

    for rel in unlisted_files:
        print(f"::warning file={rel}::Markdown file is not listed in bin/handbook-manifest.json")

    if unexpected_prefixes:
        for key, url in unexpected_prefixes:
            print(f"::error file=bin/handbook-manifest.json::Entry '{key}' has unexpected markdown_source prefix: {url}")

    if missing_files:
        for key, rel_path in missing_files:
            print(f"::error file=bin/handbook-manifest.json::Entry '{key}' points to missing file: {rel_path}")

    if unexpected_prefixes or missing_files:
        print(
            f"Validation failed: {len(missing_files)} missing file(s), "
            f"{len(unexpected_prefixes)} unexpected URL prefix(es), "
            f"{len(unlisted_files)} unlisted markdown file(s)."
        )
        return 1

    print(
        f"Manifest valid: {len(referenced_paths)} entries checked, 0 missing files, "
        f"{len(unlisted_files)} unlisted markdown warning(s)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
