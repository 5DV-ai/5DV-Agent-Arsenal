#!/usr/bin/env python3
"""Regression check: generated catalog entries must be visible to Git."""

import json
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "_catalog" / "catalog.json"


def visible_paths():
    result = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        check=True,
        capture_output=True,
    )
    files = {
        value.decode("utf-8", errors="surrogateescape").replace("\\", "/")
        for value in result.stdout.split(b"\0")
        if value
    }
    directories = set()
    for path in files:
        parts = path.split("/")[:-1]
        for index in range(1, len(parts) + 1):
            directories.add("/".join(parts[:index]))
    return files, directories


class CatalogVisibilityTest(unittest.TestCase):
    def test_every_component_is_tracked_or_non_ignored(self):
        files, directories = visible_paths()
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        hidden = [
            component["path"]
            for component in catalog["components"]
            if component["path"] not in files and component["path"] not in directories
        ]
        self.assertEqual([], hidden)


if __name__ == "__main__":
    unittest.main()
