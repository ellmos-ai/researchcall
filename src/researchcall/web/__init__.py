"""Bilingual web surface on the eight-station research pipeline.

It renders what ``researchcall.forms`` provides and drives what
``researchcall.runner`` already does. It invents no setting and it cannot place a
call.
"""

from __future__ import annotations

from typing import Any

__all__ = ["create_app", "main"]


def __getattr__(name: str) -> Any:
    # ``app`` needs the optional ``web`` extra (FastAPI). Loading it only on
    # request keeps the standard-library submodules (``test_mode``, ``i18n``,
    # ``workspace``) importable without that extra.
    if name in __all__:
        from . import app

        return getattr(app, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
