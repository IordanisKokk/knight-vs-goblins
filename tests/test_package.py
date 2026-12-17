"""Smoke tests for the project scaffold."""

from importlib import import_module


def test_package_can_be_imported() -> None:
    """Verify that the src-layout package is installed and importable."""
    import_module("knights_vs_zombies")
