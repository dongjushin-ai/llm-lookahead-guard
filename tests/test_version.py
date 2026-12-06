import re
from pathlib import Path

import lookahead_guard


def test_pyproject_version_matches_package_version():
    # The release workflow refuses a tag that differs from pyproject; keep __version__ in step too.
    text = (Path(__file__).resolve().parent.parent / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version = "([^"]+)"', text, re.MULTILINE)
    assert match, "version not found in pyproject.toml"
    assert match.group(1) == lookahead_guard.__version__
