"""Unit tests for the Hello World application."""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure the repository root is importable when tests are run from any location.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import get_greeting


def test_get_greeting_returns_expected_text() -> None:
    """Ensure the greeting exactly matches the required output text."""
    assert get_greeting() == "Hello xelpr0x from Codex"
