"""Smoke tests: the package installs and imports correctly."""

from pathlib import Path

import fml
import fml.foundations

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_top_level_package_imports() -> None:
    assert fml.__name__ == "fml"
    assert fml.foundations.__name__ == "fml.foundations"


def test_package_resolves_to_src_layout() -> None:
    """The editable install must point into ``src/`` so edits apply without reinstalling."""
    expected = PROJECT_ROOT / "src" / "fml"
    assert Path(fml.__file__).resolve().parent == expected
