# -*- coding: utf-8 -*-
"""The wheel must hold every package: 1.0.9 was released without ``wparc.wpapi.index``."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_every_package_is_listed_in_pyproject():
    text = (ROOT / "pyproject.toml").read_text(encoding="utf8")
    listed = re.search(r"^packages = \[(.*?)\]", text, re.MULTILINE | re.DOTALL).group(1)
    packages = {
        ".".join(path.parent.relative_to(ROOT).parts) for path in ROOT.glob("wparc/**/__init__.py")
    }
    assert set(re.findall(r'"([^"]+)"', listed)) == packages
