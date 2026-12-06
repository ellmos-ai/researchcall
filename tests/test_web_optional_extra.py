"""The standard-library parts of ``researchcall.web`` must not need FastAPI.

``tests/test_web.py`` imports ``researchcall.web.test_mode`` before it checks
for the optional ``web`` extra. When the package imported ``app`` eagerly, that
import failed without FastAPI and the whole module errored during collection
instead of being skipped.
"""

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"

SCRIPT = """
import sys
sys.path.insert(0, {src!r})
sys.modules["fastapi"] = None  # makes every `import fastapi` raise ImportError
from researchcall.web import i18n, test_mode, workspace
import researchcall.web as web
try:
    web.create_app
except ImportError:
    print("ok")
"""


class WebPackageWithoutTheExtra(unittest.TestCase):
    def test_stdlib_submodules_import_without_fastapi(self) -> None:
        result = subprocess.run(
            [sys.executable, "-c", SCRIPT.format(src=str(SRC))],
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "ok")


if __name__ == "__main__":
    unittest.main()
