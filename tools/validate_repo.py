#!/usr/bin/env python3
"""Offline repository validator CLI for Eh-unifi (stdlib only)."""

from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    suite = unittest.defaultTestLoader.loadTestsFromName("tests.test_repo_structure")
    runner = unittest.TextTestRunner(verbosity=1, stream=sys.stdout)
    result = runner.run(suite)
    if not result.wasSuccessful():
        return 1
    print(f"VALIDATE_REPO_OK ({result.testsRun} structure checks passed)")
    return 0


if __name__ == "__main__":
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    raise SystemExit(main())
