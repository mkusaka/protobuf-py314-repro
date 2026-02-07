"""Minimal reproduction: protobuf 6.x + Python 3.14 raises TypeError."""

import sys


def test_import_protobuf():
    """Importing google.protobuf.descriptor triggers the error on Python 3.14."""
    from google.protobuf import descriptor  # noqa: F401


def test_python_version():
    print(f"Python version: {sys.version}")
